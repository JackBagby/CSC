from enum import IntEnum

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.colors import ListedColormap


class State(IntEnum):
    EMPTY = 0
    TREE = 1
    BURNING = 2
    BURNT = 3



def build_kernel(base=3.0, wind=0.0, wind_dir=0.0, radius=None):

    if not 0 <= wind < 1:
        raise ValueError("wind must satisfy 0 <= wind < 1")

    if radius is None:
        if base <= 1:
            raise ValueError("give an explicit radius when base <= 1")
        radius = 1 + (1 + wind) * np.log(100) / np.log(base)

    r = int(np.floor(radius))
    dy, dx = np.mgrid[-r:r + 1, -r:r + 1]v
    dy, dx = dy.ravel(), dx.ravel()
    d = np.hypot(dx, dy)

    keep = (d > 0) & (d <= radius + 1e-9)  
    dy, dx, d = dy[keep], dx[keep], d[keep]


    a = np.radians(wind_dir)
    wx, wy = np.cos(a), np.sin(a)
    cos_theta = (dx * wx + dy * wy) / d

    probs = base ** ((1 - d) / (1 + wind * cos_theta))
    probs = np.clip(probs, 0, 1)

    offsets = np.column_stack([dy, dx]).astype(int)
    return offsets, probs


def simulate(n, density, offsets, probs, start="left", rng=None, record=False):
    """
    Run one fire on an n x n grid until it burns out.

    start : "left"   ignite every tree in the left column
            "top"    ignite every tree in the top row
            "center" ignite one tree in the middle

    Returns a dict with
      burned_fraction : burnt trees / all trees
      crossed         : True if fire reached the opposite edge
                        (left -> right column, top -> bottom row)
      steps           : number of time steps until the fire went out
      frames          : list of grids (only if record=True)
    """
    rng = np.random.default_rng(rng)

    grid = np.where(rng.random((n, n)) < density, State.TREE, State.EMPTY)
    grid = grid.astype(np.int8)

    if start == "left":
        col = grid[:, 0]
        col[col == State.TREE] = State.BURNING
    elif start == "top":
        row = grid[0, :]
        row[row == State.TREE] = State.BURNING
    elif start == "center":
        grid[n // 2, n // 2] = State.BURNING
    else:
        raise ValueError("start must be 'left', 'top' or 'center'")

    n_trees = np.count_nonzero(grid != State.EMPTY)
    burning = np.argwhere(grid == State.BURNING)
    frames = [grid.copy()] if record else None
    steps = 0

    while len(burning) > 0:
        targets = (burning[:, None, :] + offsets[None, :, :]).reshape(-1, 2)
        p = np.tile(probs, len(burning))

        inside = np.all((targets >= 0) & (targets < n), axis=1)
        targets, p = targets[inside], p[inside]
        is_tree = grid[targets[:, 0], targets[:, 1]] == State.TREE
        targets, p = targets[is_tree], p[is_tree]

        hit = rng.random(len(p)) < p
        new = targets[hit]

        grid[burning[:, 0], burning[:, 1]] = State.BURNT
        flat = np.unique(new[:, 0] * n + new[:, 1])
        burning = np.column_stack([flat // n, flat % n])
        grid[burning[:, 0], burning[:, 1]] = State.BURNING

        steps += 1
        if record:
            frames.append(grid.copy())

    burnt = grid == State.BURNT
    if start == "left":
        crossed = bool(burnt[:, -1].any())
    elif start == "top":
        crossed = bool(burnt[-1, :].any())
    else:
        crossed = bool(burnt[0, :].any() or burnt[-1, :].any()
                       or burnt[:, 0].any() or burnt[:, -1].any())

    return {
        "burned_fraction": burnt.sum() / max(n_trees, 1),
        "crossed": crossed,
        "steps": steps,
        "frames": frames,
    }


def density_sweep(densities, n=100, runs=20, start="left", seed=0, **kernel_args):
    """
    Average many runs at each density.

    Returns arrays (same length as densities):
      mean burned fraction, crossing probability
    """
    offsets, probs = build_kernel(**kernel_args)
    rng = np.random.default_rng(seed)
    burned = np.zeros(len(densities))
    crossed = np.zeros(len(densities))

    for i, rho in enumerate(densities):
        for _ in range(runs):
            out = simulate(n, rho, offsets, probs, start=start, rng=rng)
            burned[i] += out["burned_fraction"]
            crossed[i] += out["crossed"]
    return burned / runs, crossed / runs


def estimate_threshold(densities, crossing_prob):
    """Density where crossing probability first reaches 0.5 (linear interpolation)."""
    idx = np.argmax(crossing_prob >= 0.5)
    if crossing_prob[idx] < 0.5:
        return np.nan
    if idx == 0:
        return densities[0]
    x0, x1 = densities[idx - 1], densities[idx]
    y0, y1 = crossing_prob[idx - 1], crossing_prob[idx]
    return x0 + (0.5 - y0) * (x1 - x0) / (y1 - y0)


CMAP = ListedColormap(["white", "forestgreen", "orangered", "dimgray"])


def animate(n=150, density=0.5, start="center", seed=1, save_as=None, **kernel_args):
    """Show (or save as .gif) one fire spreading."""
    offsets, probs = build_kernel(**kernel_args)
    out = simulate(n, density, offsets, probs, start=start, rng=seed, record=True)
    frames = out["frames"]

    fig, ax = plt.subplots(figsize=(5, 5))
    img = ax.imshow(frames[0], cmap=CMAP, vmin=0, vmax=3, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    title = ax.set_title("")

    def update(i):
        img.set_data(frames[i])
        title.set_text(f"step {i}")
        return img, title

    anim = animation.FuncAnimation(fig, update, frames=len(frames), interval=60)
    if save_as:
        anim.save(save_as, writer="pillow", fps=15)
        plt.close(fig)
    else:
        plt.show()
    return anim


def validate(n=100, runs=20):
    """
    Check against known percolation thresholds.
    base = 1 makes every neighbor within the radius ignite (p = 1):
      radius 1   -> 4 neighbors, expect ~0.593
      radius 1.5 -> 8 neighbors, expect ~0.407
    """
    densities = np.arange(0.30, 0.75, 0.01)
    for radius, expected in [(1.0, 0.593), (1.5, 0.407)]:
        _, cross = density_sweep(densities, n=n, runs=runs, base=1.0, radius=radius)
        est = estimate_threshold(densities, cross)
        print(f"radius {radius}: threshold {est:.3f} (expected ~{expected})")


def wind_experiment(base=3.0, winds=(0.0, 0.3, 0.6), n=100, runs=20):
    """
    Burned fraction and crossing probability vs density for several winds.
    Downwind: fire starts on the left, wind blows right.
    Crosswind: fire starts on the top, wind blows right.
    """
    densities = np.arange(0.0, 0.61, 0.02)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    for w in winds:
        burned, cross_down = density_sweep(
            densities, n=n, runs=runs, start="left", base=base, wind=w, wind_dir=0)
        _, cross_cross = density_sweep(
            densities, n=n, runs=runs, start="top", base=base, wind=w, wind_dir=0)

        axes[0].plot(densities, burned, "o-", ms=3, label=f"w = {w}")
        line, = axes[1].plot(densities, cross_down, "o-", ms=3, label=f"w = {w}, downwind")
        axes[1].plot(densities, cross_cross, "s--", ms=3, color=line.get_color(),
                     label=f"w = {w}, crosswind")

        print(f"w = {w}: threshold downwind {estimate_threshold(densities, cross_down):.3f}, "
              f"crosswind {estimate_threshold(densities, cross_cross):.3f}")

    axes[0].set(xlabel="tree density", ylabel="fraction of trees burned",
                title=f"Burned fraction (base = {base})")
    axes[1].set(xlabel="tree density", ylabel="probability fire crosses forest",
                title="Crossing probability")
    for ax in axes:
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def heatmap(base=3.0, n=80, runs=10):
    """Fraction burned over a grid of density x wind (fire starts on the left)."""
    densities = np.arange(0.0, 0.61, 0.03)
    winds = np.arange(0.0, 0.81, 0.1)
    result = np.zeros((len(winds), len(densities)))
    for i, w in enumerate(winds):
        result[i], _ = density_sweep(densities, n=n, runs=runs, start="left",
                                     base=base, wind=w, wind_dir=0)

    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow(result, origin="lower", aspect="auto", cmap="inferno",
                   extent=[densities[0], densities[-1], winds[0], winds[-1]])
    fig.colorbar(im, label="fraction of trees burned")
    ax.set(xlabel="tree density", ylabel="wind strength w",
           title=f"Fire spread, downwind (base = {base})")
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    print("Validation:")
    validate(n=200, runs=100)

    print("\nWind experiment:")
    wind_experiment(base=3.0, n=200, runs=100).savefig("wind_experiment.png", dpi=150)

    heatmap(base=3.0, n=80, runs=10).savefig("heatmap.png", dpi=150)

    animate(n=150, density=0.35, base=3.0, wind=0.5, wind_dir=0,
            start="center", save_as="fire.gif")
    print("\nSaved wind_experiment.png, heatmap.png, fire.gif")