N, K, Q = list(map(int, input().split()))
ans = [K for _ in range(N)]


for _ in range(Q):
    A = int(input())
    ans[A - 1] += 1

ans = list(x - Q for x in ans)

for j in ans:
    if 0 >= j:
        print("No")
    else:
        print("Yes")
