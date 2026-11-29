N = int(input())
X = list(map(int, input().split()))
ans = 10**6

for i in range(1, 101):
    tem = sum((X[j] - i) ** 2 for j in range(N))
    if ans >= tem:
        ans = tem

print(ans)
