from queue import PriorityQueue

# Graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node name: ")
    neighbors = input(f"Enter neighbors of {node} separated by space: ").split()
    graph[node] = neighbors

# Heuristic values
heuristic = {}

for node in graph:
    h = int(input(f"Enter heuristic value for {node}: "))
    heuristic[node] = h

# Start and goal
start = input("Enter start node: ")
goal = input("Enter goal node: ")


def best_first_search(start, goal):

    visited = set()
    pq = PriorityQueue()

    # Store path
    parent = {}

    pq.put((heuristic[start], start))
    parent[start] = None

    while not pq.empty():

        h, current = pq.get()

        if current in visited:
            continue

        visited.add(current)

        # Goal found
        if current == goal:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
            return path

        # Add neighbors
        for neighbor in graph[current]:

            if neighbor not in visited:
                pq.put((heuristic[neighbor], neighbor))

                if neighbor not in parent:
                    parent[neighbor] = current

    return None


# Run algorithm
path = best_first_search(start, goal)

# Print result
if path:
    print(f"\nPath from {start} to {goal}: {path}")
else:
    print(f"\nNo path found from {start} to {goal}")