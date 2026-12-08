import random

def fitness(x):
    return x ** 2

NUM_PARTICLES = 10
MAX_ITERATIONS = 20
W = 0.7
C1 = 1.5
C2 = 1.5

MIN_POSITION = -10
MAX_POSITION = 10
MIN_VELOCITY = -2
MAX_VELOCITY = 2

particles = []

for _ in range(NUM_PARTICLES):
    position = random.uniform(MIN_POSITION, MAX_POSITION)
    velocity = random.uniform(MIN_VELOCITY, MAX_VELOCITY)

    particles.append({
        "position": position,
        "velocity": velocity,
        "best_position": position,
        "best_fitness": fitness(position)
    })

global_best_position = max(
    particles,
    key=lambda p: p["best_fitness"]
)["best_position"]

global_best_fitness = fitness(global_best_position)

for iteration in range(MAX_ITERATIONS):

    for particle in particles:
        current_fitness = fitness(particle["position"])

        if current_fitness > particle["best_fitness"]:
            particle["best_fitness"] = current_fitness
            particle["best_position"] = particle["position"]

        if current_fitness > global_best_fitness:
            global_best_fitness = current_fitness
            global_best_position = particle["position"]

    for particle in particles:
        r1 = random.random()
        r2 = random.random()

        particle["velocity"] = (
            W * particle["velocity"]
            + C1 * r1 * (particle["best_position"] - particle["position"])
            + C2 * r2 * (global_best_position - particle["position"])
        )

        particle["velocity"] = max(
            MIN_VELOCITY,
            min(MAX_VELOCITY, particle["velocity"])
        )

        particle["position"] += particle["velocity"]

        particle["position"] = max(
            MIN_POSITION,
            min(MAX_POSITION, particle["position"])
        )

    print(
        f"Iteration {iteration + 1}: "
        f"Best x = {global_best_position:.4f}, "
        f"Fitness = {global_best_fitness:.4f}"
    )

print("\nFinal Result")
print("Best Position:", global_best_position)
print("Best Fitness:", global_best_fitness)