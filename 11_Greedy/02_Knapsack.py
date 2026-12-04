def Knapsack(W, weights, benefits):
    n = len(weights)

    # Initialize the DP table
    B = [[0] * (W + 1) for _ in range(n + 1)]

    # Build the DP table
    for i in range(1, n + 1):
        for w in range(W + 1):

            # If the item fits in the knapsack
            if weights[i - 1] <= w:
                B[i][w] = max(
                    B[i - 1][w],
                    benefits[i - 1] + B[i - 1][w - weights[i - 1]]
                )

            # If the item is too heavy
            else:
                B[i][w] = B[i - 1][w]

    return B[n][W]

W = 5
weights = [2, 3, 4, 5]
benefits = [3, 4, 5, 6]

print("Maximum benefit:", Knapsack(W, weights, benefits))