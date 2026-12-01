n = int(input())
L = sorted(list(map(int, input().split())))
ans = [0, 0]
for i in range(n // 2):
    ans[0] += abs(L[i] - (1 + 2 * i))
    ans[1] += abs(L[i] - (2 + 2 * i))
print(min(ans))
