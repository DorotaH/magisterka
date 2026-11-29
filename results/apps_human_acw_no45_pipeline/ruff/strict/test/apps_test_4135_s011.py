def go():
    n = int(input())
    s = list(input())
    for i in range(1, 1 + n):
        if n % i == 0:
            s[:i] = s[:i][::-1]
    return "".join(s)


print(go())
