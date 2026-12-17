# Cellular Automata-Based Task Scheduling
# Sequential and Parallel Scheduling
import random
print("Name: Abbas Khan")
print("Usn: 1BM25CS400")

tasks = {
    0: 4,
    1: 3,
    2: 2,
    3: 5
}

dependencies = {
    0: [],
    1: [0],
    2: [0],
    3: [1, 2]
}

COMMUNICATION_COST = 1

PROCESSORS = 2


def calculate_makespan(allocation):

    finish = {}
    processor_time = [0, 0]

    for task in tasks:

        processor = allocation[task]

        ready_time = 0

        for parent in dependencies[task]:

            delay = 0

            if allocation[parent] != processor:
                delay = COMMUNICATION_COST

            ready_time = max(
                ready_time,
                finish[parent] + delay
            )

        start_time = max(
            processor_time[processor],
            ready_time
        )

        finish[task] = start_time + tasks[task]

        processor_time[processor] = finish[task]

    return max(finish.values())


def initialize_cells():

    return {
        task: random.randint(0, 1)
        for task in tasks
    }


def sequential_ca(allocation):

    allocation = allocation.copy()

    for task in tasks:

        current_time = calculate_makespan(allocation)

        new_allocation = allocation.copy()

        new_allocation[task] = 1 - allocation[task]

        new_time = calculate_makespan(new_allocation)

        if new_time < current_time:
            allocation = new_allocation

    return allocation


def parallel_ca(allocation):

    allocation = allocation.copy()

    current_time = calculate_makespan(allocation)

    candidates = []

    for task in tasks:

        new_allocation = allocation.copy()

        new_allocation[task] = 1 - allocation[task]

        new_time = calculate_makespan(new_allocation)

        if new_time < current_time:
            candidates.append(
                (new_time, task)
            )

    if candidates:

        candidates.sort()

        updated = allocation.copy()

        for _, task in candidates:
            updated[task] = 1 - allocation[task]

        if calculate_makespan(updated) < current_time:
            allocation = updated

        else:
            best_task = candidates[0][1]
            allocation[best_task] = 1 - allocation[best_task]

    return allocation


def run_scheduler(method, initial):

    allocation = initial.copy()

    print("\n", method, "Scheduling")

    for iteration in range(10):

        if method == "Sequential CA":
            new_allocation = sequential_ca(allocation)

        else:
            new_allocation = parallel_ca(allocation)

        allocation = new_allocation

        makespan = calculate_makespan(allocation)

        print(
            "Iteration:", iteration + 1,
            "| Allocation:", allocation,
            "| Execution time:", makespan
        )

    return allocation, calculate_makespan(allocation)


random.seed(10)

initial_allocation = initialize_cells()

print("Initial Task Allocation:", initial_allocation)
print("Initial Execution Time:",
      calculate_makespan(initial_allocation))

seq_allocation, seq_time = run_scheduler(
    "Sequential CA",
    initial_allocation
)

par_allocation, par_time = run_scheduler(
    "Parallel CA",
    initial_allocation
)

print("\n========== FINAL RESULTS ==========")

print("Sequential CA Execution Time:", seq_time)

print("Parallel CA Execution Time:", par_time)

print("Sequential Allocation:", seq_allocation)

print("Parallel Allocation:", par_allocation)

if seq_time < par_time:
    print("Sequential CA gives better scheduling.")

elif par_time < seq_time:
    print("Parallel CA gives better scheduling.")

else:
    print("Both methods give equal execution time.")
