class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    def dls(self, start, goal, limit):
        return self._recursive_dls(start, goal, limit, [])

    def _recursive_dls(self, node, goal, limit, path):
        path.append(node)

        if node == goal:
            return path.copy()

        if limit <= 0:
            path.pop()
            return None

        for neighbor in self.graph.get(node, []):
            if neighbor not in path:
                result = self._recursive_dls(neighbor, goal, limit - 1, path)
                if result is not None:
                    return result
        path.pop()
        return None
    
if __name__ == "__main__":
    g = Graph()

    edges = [
        ('A', 'B'),
        ('A', 'C'),
        ('B', 'D'),
        ('B', 'E'),
        ('C', 'F'),
        ('E', 'F')
    ]

    for u, v in edges:
        g.add_edge(u, v)

    print("Graph:", g.graph)

    start = input("Enter start node: ")
    goal = input("Enter goal node: ")
    limit = int(input("Enter depth limit: "))

    result = g.dls(start, goal, limit)

    if result:
        print("Path found:", " -> ".join(result))
    else:
        print("No path found within depth limit")