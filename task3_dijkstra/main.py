import heapq
from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()

    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))
        self.vertices.add(u)
        self.vertices.add(v)

    def dijkstra(self, start):
        distances = {v: float('inf') for v in self.vertices}
        distances[start] = 0
        previous = {v: None for v in self.vertices}
        heap = [(0, start)]
        visited = set()

        while heap:
            current_dist, current = heapq.heappop(heap)
            if current in visited:
                continue
            visited.add(current)

            for neighbor, weight in self.graph[current]:
                if neighbor not in visited:
                    new_dist = distances[current] + weight
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current
                        heapq.heappush(heap, (new_dist, neighbor))

        return distances, previous

    def get_path(self, previous, start, end):
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()
        return path if path[0] == start else None


if __name__ == "__main__":
    g = Graph()
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    start = 'A'
    distances, previous = g.dijkstra(start)

    print(f"Найкоротші шляхи від вершини {start}:\n")
    for v in sorted(distances):
        if v == start:
            continue
        dist = distances[v]
        if dist == float('inf'):
            print(f"  {v}: недосяжна")
        else:
            path = g.get_path(previous, start, v)
            print(f"  {v}: {' -> '.join(map(str, path))} (відстань: {dist})")
