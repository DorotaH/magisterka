a, b, k = map(int, input().split())

n = min(a, b)

count = 0
for i in reversed(range(1, n + 1)):
    if 0 == a % i and 0 == b % i:
        count = count + 1
    if k == count:
        print(i)
        break
