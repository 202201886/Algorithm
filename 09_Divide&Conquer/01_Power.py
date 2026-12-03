def Power(base, exp):
    # Base case
    if exp == 1:
        return base
    if exp == 0:
        return 1

    # Divide the exponent in half
    base2 = Power(base, exp // 2)

    # Even exponent
    if exp % 2 == 0:
        return base2 * base2

    # Odd exponent
    else:
        return base2 * base2 * base
    
print(Power(2, 10))
print(Power(3, 5))
print(Power(5, 0))