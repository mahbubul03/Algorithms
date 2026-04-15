def depth_limited_search(graph, current, goal, limit, path):
    path.append(current)

    if current == goal:
        return path.copy()

    if limit <= 0:
        path.pop()
        return None

    for neighbor in graph.get(current, []):
        if neighbor not in path:
            result = depth_limited_search(graph, neighbor, goal, limit - 1, path)
            if result:
                return result

    path.pop()
    return None

graph = {}

n = int(input("Enter number of edges: "))

print("Enter edges (format: u v):")
for _ in range(n):
    u, v = input().split()
    if u not in graph:
        graph[u] = []
    graph[u].append(v)

start = input("Enter start node: ")
goal = input("Enter goal node: ")
limit = int(input("Enter depth limit: "))

result = depth_limited_search(graph, start, goal, limit, [])

print("\nGraph:", graph)

if result:
    print("Path found:", " -> ".join(result))
else:
    print("No path found within depth limit")