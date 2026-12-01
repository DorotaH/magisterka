N = int(input())
L = list(map(int, input().split()))

ans = 0
for i in range(N):
    ans += L[i]
if not max(L) < sum(L) - max(L):
    print("No")
else:
    print("Yes")
