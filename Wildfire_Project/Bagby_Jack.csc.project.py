import numpy as np
import matplotlib.pyplot as plt, random, math
from enum import Enum
import matplotlib.colors as mcolors

distance_decay = 3
rng = np.random.default_rng()

class CellType(Enum):
    EMPTY = 0
    TREE = 1
    BURNING = 2
    BURNT = 3

def main():
    grid = build_forest(5, 0.5)
    fig, ax, img = establish_grid(grid)
    plt.show(block=False)
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(6)
    update_grid(create_grid(5), img)
    plt.show()

def create_grid(side_length):
    return np.full(
        (side_length, side_length),
        CellType.EMPTY.value,
        dtype=np.int8
    )

def build_forest(side_length, tree_density):
    grid = create_grid(side_length)

    tree_mask = np.random.random((side_length, side_length)) < tree_density
    grid[tree_mask] = CellType.TREE.value

    alltrees = np.argwhere(tree_mask)

    if len(alltrees) > 0:
        ignited_tree = alltrees[np.random.randint(len(alltrees))]
        grid[tuple(ignited_tree)] = CellType.BURNING.value

    return grid

def gridlines(ax, numerical_grid):
    side_length = len(numerical_grid)
    ax.set_xticks(np.arange(-0.5, side_length, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, side_length, 1), minor=True)
    ax.grid(which='minor', color='black', linewidth=1)
    ax.tick_params(which='minor', bottom=False, left=False)
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color('black')

    return ax

def establish_grid(grid):
    cmap = mcolors.ListedColormap(['white', 'green', 'orange', 'grey'])
    bounds = [0, 1, 2, 3, 4]
    norm = mcolors.BoundaryNorm(bounds, cmap.N)

    fig, ax = plt.subplots()

    # Create the image
    img = ax.imshow(grid, cmap=cmap, norm=norm)

    ax.set_xticks([])
    ax.set_yticks([])
    
    gridlines(ax, grid)
    
    return fig, ax, img

def update_grid(grid, img):
    img.set_data(grid)
    img.figure.canvas.draw_idle()
    plt.pause(0.1)



main()

