#optimization via gene expression algorithm
import random
import statistics
print("Name: Abbas Khan")
print("Usn: 1BM25CS400")
random.seed(42)

POPULATION_SIZE = 20
GENERATIONS = 50
LEARNING_STEPS = 5
LEARNING_RATE = 0.2
MUTATION_RATE = 0.05

def get_environment(generation):
    if generation < 25:
        return 0.3
    else:
        return 0.8


def create_population():
    return [random.uniform(0, 1)
            for _ in range(POPULATION_SIZE)]


def lifetime_learning(skill, target):
    for _ in range(LEARNING_STEPS):
        skill += LEARNING_RATE * (target - skill)
    return skill


def calculate_fitness(skill, target):
    return max(0, 1 - abs(skill - target))


def run_evolution(method):

    population = create_population()

    print("\nEvolution method:", method)

    for generation in range(GENERATIONS):

        target = get_environment(generation)

        evaluated = []

        for gene in population:

            learned_skill = lifetime_learning(gene, target)

            fitness = calculate_fitness(
                learned_skill, target
            )

            evaluated.append(
                (gene, learned_skill, fitness)
            )

        evaluated.sort(
            key=lambda x: x[2],
            reverse=True
        )

        best_half = evaluated[:POPULATION_SIZE // 2]

        avg_fitness = statistics.mean(
            item[2] for item in evaluated
        )

        if generation % 10 == 0 or generation == 49:
            print(
                f"Generation {generation + 1:02d} | "
                f"Terrain: {target:.1f} | "
                f"Average fitness: {avg_fitness:.4f}"
            )

        new_population = []

        for _ in range(POPULATION_SIZE):

            parent = random.choice(best_half)

            inherited_gene = parent[0]
            learned_skill = parent[1]

            if method == "Lamarckian":
                child_gene = learned_skill

            else:
                child_gene = inherited_gene

            child_gene += random.gauss(0, MUTATION_RATE)

            child_gene = max(0, min(1, child_gene))

            new_population.append(child_gene)

        population = new_population

    return avg_fitness


lamarckian_result = run_evolution("Lamarckian")
darwinian_result = run_evolution("Darwinian")

print("\n========== FINAL COMPARISON ==========")

print("Lamarckian fitness:",
      round(lamarckian_result, 4))

print("Darwinian fitness:",
      round(darwinian_result, 4))

if lamarckian_result > darwinian_result:
    print("Lamarckian evolution performed better.")
elif darwinian_result > lamarckian_result:
    print("Darwinian evolution performed better.")
else:
    print("Both approaches achieved equal fitness.")
