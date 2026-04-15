from queue import PriorityQueue

def best_first_search(graph, start, goal, heuristic):
    visited = set()
    pq = PriorityQueue()

    pq.put((heuristic[start], start, [start]))

    while not pq.empty():
        h, current, path = pq.get()

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return path

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                pq.put((heuristic[neighbor], neighbor, path + [neighbor]))

    return None

graph = {}

n = int(input("Enter number of edges: "))
print("Enter edges (format: u v):")

for _ in range(n):
    u, v = input().split()
    if u not in graph:
        graph[u] = []
    graph[u].append(v)

heuristic = {}
nodes = set(graph.keys())

for neighbors in graph.values():
    for node in neighbors:
        nodes.add(node)

print("\nEnter heuristic values for each node:")
for node in nodes:
    heuristic[node] = int(input(f"h({node}) = "))

start = input("\nEnter start node: ")
goal = input("Enter goal node: ")

result = best_first_search(graph, start, goal, heuristic)

print("\nGraph:", graph)
print("Heuristic:", heuristic)

if result:
    print("Path found:", " -> ".join(result))
else:
    print("No path found")