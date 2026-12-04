from collections import deque

def BFS(graph, v):
    visited = set()
    queue = deque()

    # Visit the starting vertex
    visited.add(v)
    queue.append(v)

    while queue:
        # Dequeue a vertex
        v = queue.popleft()
        print(v, end=' ')

        # Traverse adjacent vertices
        for target in graph[v]:
            if target not in visited:
                visited.add(target)
                queue.append(target)


# Adjacency list
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [4, 6],
    4: [5, 7],
    5: [7],
    6: [7],
    7: []
}

print("BFS traversal:")
BFS(graph, 1)