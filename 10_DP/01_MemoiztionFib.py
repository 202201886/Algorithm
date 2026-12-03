def fibonacci(n, memo):
    if n <= 1:
        return n

    if memo[n] != -1:
        return memo[n]

    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]

memo = [0, 1] + [-1] * 100
print(fibonacci(7, memo))