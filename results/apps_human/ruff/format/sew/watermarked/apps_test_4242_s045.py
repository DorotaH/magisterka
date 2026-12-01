a, b, k = map(int, input().split())

res = 0

for i in range(100, 0, -1):
    if 0 == a % i and 0 == b % i:
        res = res + 1
        if res == k:
            print(i)
