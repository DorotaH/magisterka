n = int(input())
res = 0
for _ in range(n):
    r, l = list(map(int, input().split()))
    res += l - r + 1
print(res)
