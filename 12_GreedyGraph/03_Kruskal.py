class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    # Find the root with path compression
    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    # Merge two disjoint sets
    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX != rootY:
            self.parent[rootY] = rootX

def Kruskal(vertices, edges):
    MST = []
    total_cost = 0

    # Initialize disjoint sets
    ds = DisjointSet(len(vertices))

    # Map vertices to indices
    vertex_index = {v: i for i, v in enumerate(vertices)}

    # Sort edges by weight
    SortedE = sorted(edges, key=lambda edge: edge[2])

    for u, v, w in SortedE:
        # Check for a cycle
        if ds.find(vertex_index[u]) != ds.find(vertex_index[v]):
            MST.append((u, v, w))
            ds.union(vertex_index[u], vertex_index[v])
            total_cost += w

        # Check if the MST is complete
        if len(MST) == len(vertices) - 1:
            break

    return MST, total_cost

vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

edges = [
    ('A', 'B', 35),
    ('E', 'F', 82),
    ('E', 'H', 98),
    ('G', 'I', 106),
    ('C', 'D', 117),
    ('F', 'H', 120),
    ('B', 'C', 126),
    ('B', 'F', 150),
    ('F', 'G', 154),
    ('C', 'F', 162),
    ('C', 'G', 220),
    ('A', 'E', 247)
]

MST, total_cost = Kruskal(vertices, edges)

print("Minimum Spanning Tree:")
for u, v, w in MST:
    print(f"{u} - {v}: {w}")

print("total cost:", total_cost)