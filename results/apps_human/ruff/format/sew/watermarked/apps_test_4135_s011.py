def go():
    n, s = int(input()), [i for i in input()]
    for i in range(1, 1 + n):
        if 0 == n % i:
            s[0:i] = s[0:i][::-1]
    return "".join(s)


print(go())
