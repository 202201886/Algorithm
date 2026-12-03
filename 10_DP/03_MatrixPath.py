def matrixPath(m):
    n = len(m)

    c = [[0] * n for _ in range(n)]

    # Starting point
    c[0][0] = m[0][0]

    # Initialize the first row
    for j in range(1, n):
        c[0][j] = c[0][j - 1] + m[0][j]

    # Initialize the first column
    for i in range(1, n):
        c[i][0] = c[i - 1][0] + m[i][0]

    # Fill the DP table
    for i in range(1, n):
        for j in range(1, n):
            c[i][j] = m[i][j] + min(c[i - 1][j], c[i][j - 1])

    return c[n - 1][n - 1]

m = [
    [6, 7, 12, 5],
    [5, 3, 11, 18],
    [7, 17, 3, 3],
    [8, 10, 14, 9]
]

print("Minimum cost:", matrixPath(m))