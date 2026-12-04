import heapq

def Prim(graph, r):
    MST = set()
    d = {v: float('inf') for v in graph}
    tree = {v: None for v in graph}

    # Initialize the starting vertex
    d[r] = 0
    heap = [(0, r)]

    while heap:
        cost, u = heapq.heappop(heap)

        # Skip selected vertices
        if u in MST:
            continue

        MST.add(u)

        # Update adjacent vertices
        for v, w in graph[u]:
            if v not in MST and w < d[v]:
                d[v] = w
                tree[v] = u
                heapq.heappush(heap, (d[v], v))

    # Construct the MST edges
    edges = []
    total_cost = 0

    for v in tree:
        if tree[v] is not None:
            edges.append((tree[v], v, d[v]))
            total_cost += d[v]

    return edges, total_cost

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

MST, total_cost = Prim(graph, 'B')

print("Minimum Spanning Tree:")
for u, v, w in MST:
    print(f"{u} - {v}: {w}")

print("Total cost:", total_cost)