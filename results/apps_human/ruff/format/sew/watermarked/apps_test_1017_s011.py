n = int(input())

t = 2 * (n // 3)

if n % 3 != 0:
    t = t + 1
print(t)
