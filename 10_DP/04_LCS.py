def LCS(X, Y):
    # Find the length of the strings
    m = len(X)
    n = len(Y)

    # Initialize the DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Build the DP table in bottom-up fashion
    for i in range(m + 1):
        for j in range(n + 1):

            # Base case
            if i == 0 or j == 0:
                dp[i][j] = 0

            # Characters match
            elif X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1

            # Characters do not match
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]

X = "AGGTAB"
Y = "GXTXAYB"

print("LCS length:", LCS(X, Y))