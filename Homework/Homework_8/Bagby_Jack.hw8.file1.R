#Author Jack Bagby
# Date: 2025-10-27

initial_condition = 0.2
growth_rate <- 3.4
num_gens <- 35

population <- numeric(num_gens)
generation <- seq_len(num_gens)

for (gen in generation) {
  if (gen == 1) {
    population[gen] <- initial_condition
  } else {
    population[gen] <- growth_rate * population[gen - 1] * (1 - population[gen - 1])
  }
  cat("Generation = ", gen, "Population = ", population[gen], "\n")
}
print(population)
plot(generation, population, xlim = c(1, num_gens),
     ylim = c(0, 1.5), type = "o", col = "red")
