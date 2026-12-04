def CoinChange(change):
    coins = [500, 100, 50, 10]
    count = 0

    for coin in coins:
        # Calculate the number of coins
        num = change // coin
        count += num

        # Update the remaining change
        change %= coin

        if num > 0:
            print(f"{coin} won: {num}")

    return count

price = 1200
payment = 2000
change = payment - price

print("Change:", change)
print("Total coins:", CoinChange(change))