N, K, Q = list(map(int, input().split()))
ans = [K for _ in range(N)]


for i in range(0, Q):
    A = int(input())
    ans[A - 1] += 1

ans = list([x - Q for x in ans])

for j in ans:
    if not j <= 0:
        print("Yes")
    else:
        print("No")
