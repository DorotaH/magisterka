r = int(input())


def factorise(n):
    # n is an odd number and we've ruled out 1 already
    factors, guess = [], 3
    while n > guess:
        exponent = 1
        while n % guess == 0:
            factors.append(pow(guess, exponent))
            n //= guess
            factors.append(n)
            exponent += 1
        guess += 2
    return sorted(factors)


if not r % 2 == 1:
    """r -= 1
    # solve x(x + 2y + 1)
    factors = factorise(r)
    for x in factors:
        y = (-x -1 + 15/x)/2
        if y % 1 == 0:
            print(x, y)
            return
    else:"""
    print("NO")
else:
    x = 1
    y = (r - 3) // 2
    if y > 0:
        print(x, y)
    else:
        print("NO")
