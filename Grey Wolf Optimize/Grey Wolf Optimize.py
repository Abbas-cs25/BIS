# Grey Wolf Optimize
import numpy as np
print("Name: Abbas Khan")
print("Usn: 1BM25CS400")  
nodes = 5

capacity = np.array([
    [0, 10, 8, 0, 0],
    [0, 0, 0, 6, 5],
    [0, 0, 0, 7, 6],
    [0, 0, 0, 0, 10],
    [0, 0, 0, 0, 0]
])

wolves = 15
iterations = 50

source = 0
destination = 4

def fitness(path):
    cost = 0

    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]

        if capacity[u][v] == 0:
            return 9999

        cost += 1 / capacity[u][v]

    return cost


def generate_paths():
    return [
        [0, 1, 4],
        [0, 1, 3, 4],
        [0, 2, 4],
        [0, 2, 3, 4]
    ]


population = generate_paths()

population.sort(key=fitness)

alpha = population[0]
beta = population[1]
delta = population[2]

for iteration in range(iterations):

    population.sort(key=fitness)

    alpha = population[0]
    beta = population[1]
    delta = population[2]

    new_population = [alpha, beta, delta]

    for _ in range(wolves - 3):
        candidate = population[
            np.random.randint(len(population))
        ]
        new_population.append(candidate)

    population = new_population

    if iteration % 10 == 0:
        print(
            "Iteration:", iteration,
            "Best Route:", alpha,
            "Cost:", round(fitness(alpha), 4)
        )

best_route = min(population, key=fitness)

print("\nOptimal Route:", best_route)
print("Minimum Routing Cost:", round(fitness(best_route), 4))
