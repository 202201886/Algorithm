import heapq

def Dijkstra(graph, r):
    S = set()
    d = {v: float('inf') for v in graph}
    prev = {v: None for v in graph}

    # Initialize the starting vertex
    d[r] = 0
    heap = [(0, r)]

    while heap:
        cost, u = heapq.heappop(heap)

        # Skip finalized vertices
        if u in S:
            continue

        # Finalize the vertex
        S.add(u)

        # Update adjacent vertices
        for v, w in graph[u]:
            if v not in S and d[u] + w < d[v]:
                d[v] = d[u] + w
                prev[v] = u
                heapq.heappush(heap, (d[v], v))

    return d, prev

def getPath(prev, v):
    path = []

    while v is not None:
        path.append(v)
        v = prev[v]

    return path[::-1]

graph = {
    'A': [('B', 35), ('E', 247)],
    'B': [('A', 35), ('C', 126), ('F', 150)],
    'C': [('B', 126), ('D', 117), ('F', 162), ('G', 220)],
    'D': [('C', 117)],
    'E': [('A', 247), ('F', 82), ('H', 98)],
    'F': [('B', 150), ('C', 162), ('E', 82),
          ('G', 154), ('H', 120)],
    'G': [('C', 220), ('F', 154), ('I', 106)],
    'H': [('E', 98), ('F', 120)],
    'I': [('G', 106)]
}

start = 'B'
d, prev = Dijkstra(graph, start)

print("Shortest paths from", start)

for v in graph:
    if d[v] == float('inf'):
        print(f"{v}: Unreachable")
    else:
        path = getPath(prev, v)
        print(f"{v}: {' -> '.join(path)}, Cost: {d[v]}")