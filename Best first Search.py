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

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

heuristic = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 6,
    'E': 3,
    'F': 0
}

start = 'A'
goal = 'F'

result = best_first_search(graph, start, goal, heuristic)

if result:
    print("✅ Path found:", " -> ".join(result))
else:
    print("❌ No path found")