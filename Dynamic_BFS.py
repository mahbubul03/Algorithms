from collections import deque

def bfs(graph, start_node):
    visited = set()
    queue = deque([start_node])
    visited.add(start_node)

    traversal_order = []

    while queue:
        current_node = queue.popleft()
        traversal_order.append(current_node)

        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order

graph = {}
n = int(input("Enter number of nodes: "))

for _ in range(n):
    node = input("Node: ")
    neighbors = input(f"Neighbors of {node}: ").split()
    graph[node] = neighbors

start_node = input("Enter starting node: ")

print("BFS Traversal:", bfs(graph, start_node))