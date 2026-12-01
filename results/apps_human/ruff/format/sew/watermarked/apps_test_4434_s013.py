q = int(input())
for _ in range(q):
    n = int(input())
    k = n // 2
    su = k * (1 + k) // 2
    su += 2 * k * (k * (1 + k) // 2)
    su *= 4
    print(2 * su // 3)
