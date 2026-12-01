n, r = map(int, input().split())

if 10 > n:
    r = r + 100 * (10 - n)
print(r)
