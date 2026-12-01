N = int(input())
X = list(map(int, input().split()))
ans = 10**6

for i in range(1, 101):
    tem = 0
    for j in range(0, N):
        tem += pow((X[j] - i), 2)

    if tem <= ans:
        ans = tem

print(ans)
