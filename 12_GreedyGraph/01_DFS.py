def DFS(graph, v, visited):
    # Visit the current vertex
    print(v, end=' ')
    visited.add(v)

    # Traverse adjacent vertices
    for target in graph[v]:
        if target not in visited:
            DFS(graph, target, visited)

# Adjacency list (dictionary)
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [4, 6],
    4: [5, 7],
    5: [7],
    6: [7],
    7: []
}

visited = set()

print("DFS traversal:")
DFS(graph, 1, visited)