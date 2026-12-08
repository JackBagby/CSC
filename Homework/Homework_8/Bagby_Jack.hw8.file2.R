#Author Jack Bagby
# Date: 2025-10-27

num_gens <- 3000
gens <- seq_len(num_gens)
chaos_values <- seq_len(num_gens)
runif_values <- runif(num_gens)
growth_rate <- 4.0


initial_condition = 0.2

for (gen in gens) {
  if (gen == 1) {
    chaos_values[gen] <- initial_condition
  } else {
    chaos_values[gen] <- growth_rate * chaos_values[gen - 1] * (1 - chaos_values[gen - 1])
  }
  cat("Generation = ", gen, "Population = ", chaos_values[gen], "\n")
}
par(mfrow = c(2, 1))

# Draw the first plot

hist(chaos_values, breaks = 20)
# Draw the second plot (R automatically puts it in the next slot)
hist(runif_values, breaks = 20)

# Reset the layout back to 1x1 when you're done
par(mfrow = c(1, 1))

