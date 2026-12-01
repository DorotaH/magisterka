# ABC073
N = int(input())
L_R = [list(map(int, input().split())) for _ in range(N)]
ans = sum(r - l + 1 for l, r in L_R)
print(ans)
