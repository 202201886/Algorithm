def ThueMorse(idx):
    # Base case
    if idx == 0:
        return 0
    if idx == 1:
        return 1

    # Even index
    if idx % 2 == 0:
        return ThueMorse(idx // 2)

    # Odd index
    else:
        return 1 - ThueMorse(idx // 2)

print(ThueMorse(5))
print(ThueMorse(10))

# Generate the first 16 elements
for i in range(16):
    print(ThueMorse(i), end='')