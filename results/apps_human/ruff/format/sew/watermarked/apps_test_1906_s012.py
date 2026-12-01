n = int(input())
t = [False] * 2521
sum = 0
for a in range(0, 2521):
    t[a] = (
        0 == a % 2
        or 0 == a % 3
        or 0 == a % 4
        or 0 == a % 5
        or 0 == a % 6
        or 0 == a % 7
        or 0 == a % 8
        or 0 == a % 9
        or 0 == a % 10
    )
    if not t[a]:
        sum += 1

ret = sum * (n // 2_520)
for a in range(0, n % 2520 + 1):
    ret += not t[a]
print(ret)
