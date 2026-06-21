from queue import PriorityQueue

# Graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):

    node = input("Enter node name: ")

    m = int(input(f"Enter number of neighbors for {node}: "))

    neighbors = []

    for j in range(m):

        neighbor = input("Enter neighbor node: ")
        cost = int(input(f"Enter cost from {node} to {neighbor}: "))

        neighbors.append((neighbor, cost))

    graph[node] = neighbors


# Heuristic input
heuristic = {}

for node in graph:
    h = int(input(f"Enter heuristic value for {node}: "))
    heuristic[node] = h


# Start and goal
start = input("Enter start node: ")
goal = input("Enter goal node: ")


def a_star(start, goal):

    pq = PriorityQueue()

    # (f_cost, g_cost, node, path)
    pq.put((0, 0, start, [start]))

    visited = set()

    while not pq.empty():

        f, g, current, path = pq.get()

        if current in visited:
            continue

        visited.add(current)

        # Goal found
        if current == goal:
            return path

        # Explore neighbors
        for neighbor, cost in graph[current]:

            if neighbor not in visited:

                g_new = g + cost
                h = heuristic[neighbor]
                f_new = g_new + h

                pq.put((f_new, g_new, neighbor, path + [neighbor]))

    return None


# Run A*
path = a_star(start, goal)

# Print result
if path:
    print(f"\nPath from {start} to {goal}: {path}")
else:
    print(f"\nNo path found from {start} to {goal}")