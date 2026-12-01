a, b, k = map(int, input().split())
c = 0
for i in range(min(a, b), 0, -1):
    if 0 == a % i and 0 == b % i:
        c = c + 1
    if k == c:
        print(i)
        break
