import random
import math

cities = {
    "A": (10, 20),
    "B": (30, 40),
    "C": (50, 10),
    "D": (70, 30),
    "E": (60, 60),
}

city_names = list(cities.keys())

def distance(city1, city2):
    x1, y1 = cities[city1]
    x2, y2 = cities[city2]

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def route_distance(route):
    total_distance = 0

    for i in range(len(route)):
        city1 = route[i]
        city2 = route[(i + 1) % len(route)]
        total_distance += distance(city1, city2)

    return total_distance

def create_population(population_size):
    population = []

    for _ in range(population_size):
        route = city_names.copy()
        random.shuffle(route)
        population.append(route)

    return population

def fitness(route):
    return 1 / route_distance(route)

def selection(population, tournament_size=5):
    tournament = random.sample(population, tournament_size)
    return min(tournament, key=route_distance)

def crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))

    child = [None] * size
    child[start:end] = parent1[start:end]

    remaining = [city for city in parent2 if city not in child]
    index = 0

    for i in range(size):
        if child[i] is None:
            child[i] = remaining[index]
            index += 1

    return child

def mutation(route, mutation_rate=0.02):
    route = route.copy()

    if random.random() < mutation_rate:
        index1, index2 = random.sample(range(len(route)), 2)
        route[index1], route[index2] = route[index2], route[index1]

    return route

def genetic_algorithm(
    population_size=50,
    generations=100,
    mutation_rate=0.02
):
    population = create_population(population_size)

    best_route = None
    best_distance = float("inf")

    for generation in range(generations):

        population = sorted(population, key=route_distance)
        current_best = population[0]
        current_distance = route_distance(current_best)

        if current_distance < best_distance:
            best_route = current_best.copy()
            best_distance = current_distance

        elite_size = population_size // 10
        new_population = population[:elite_size]

        while len(new_population) < population_size:
            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)

            new_population.append(child)

        population = new_population

        if (generation + 1) % 50 == 0:
            print(
                f"Generation {generation + 1}: "
                f"Distance = {best_distance:.2f}"
            )

    return best_route, best_distance

best_route, best_distance = genetic_algorithm()

print("\nBest Route:")
print(" -> ".join(best_route + [best_route[0]]))

print("\nTotal Distance:")
print(round(best_distance, 2))