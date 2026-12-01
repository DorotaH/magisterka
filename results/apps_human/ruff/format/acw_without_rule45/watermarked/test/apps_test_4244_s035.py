ans = 1000000
n = int(input())
X = list(map(int, input().split()))
for i in range(1, 101):
    tmp = sum((x - i) ** 2 for x in X)
    ans = min(ans, tmp)
print(ans)
