n = int(input())
A = [tuple(map(int, input().split())) for _ in range(n)]

ans = sum(r - l + 1 for l, r in A)
print(ans)
