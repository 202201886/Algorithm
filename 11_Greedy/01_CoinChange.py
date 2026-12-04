def CoinChange(change):
    coins = [500, 100, 50, 10]
    count = 0
    i = 0

    while i < len(coins):
        coin = coins[i]

        num = change // coin
        count += num
        change %= coin

        if num > 0:
            print(coin, "won:", num, "개")

        i = i + 1

    return count

price = 1200
payment = 2000
change = payment - price

print("Change:", change)
print("Total coins:", CoinChange(change))