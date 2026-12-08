import random

def fitness(x):
    return x ** 2

POPULATION_SIZE = 10
CHROMOSOME_LENGTH = 5
MUTATION_RATE = 0.01
CROSSOVER_RATE = 0.8
GENERATIONS = 20

def create_population():
    population = []
    for _ in range(POPULATION_SIZE):
        chromosome = [
            random.randint(0, 1)
            for _ in range(CHROMOSOME_LENGTH)
        ]
        population.append(chromosome)
    return population

def decode(chromosome):
    binary_string = ''.join(map(str, chromosome))
    return int(binary_string, 2)

def evaluate_population(population):
    return [fitness(decode(individual)) for individual in population]

def selection(population, fitness_values):
    total_fitness = sum(fitness_values)

    if total_fitness == 0:
        return random.choice(population)

    pick = random.uniform(0, total_fitness)
    current = 0

    for individual, fit in zip(population, fitness_values):
        current += fit
        if current >= pick:
            return individual.copy()

    return population[-1].copy()

def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, CHROMOSOME_LENGTH - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2

    return parent1.copy(), parent2.copy()

def mutation(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome

def genetic_algorithm():
    population = create_population()
    best_solution = None
    best_fitness = float('-inf')

    for generation in range(GENERATIONS):
        fitness_values = evaluate_population(population)
        max_index = fitness_values.index(max(fitness_values))

        if fitness_values[max_index] > best_fitness:
            best_fitness = fitness_values[max_index]
            best_solution = population[max_index].copy()

        print(
            f"Generation {generation + 1}: "
            f"Best x = {decode(best_solution)}, "
            f"Fitness = {best_fitness}"
        )

        new_population = []

        while len(new_population) < POPULATION_SIZE:
            parent1 = selection(population, fitness_values)
            parent2 = selection(population, fitness_values)

            child1, child2 = crossover(parent1, parent2)

            child1 = mutation(child1)
            child2 = mutation(child2)

            new_population.append(child1)

            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)

        population = new_population

    print("\nFinal Result")
    print("Best chromosome:", best_solution)
    print("Best x:", decode(best_solution))
    print("Maximum fitness:", best_fitness)

genetic_algorithm()