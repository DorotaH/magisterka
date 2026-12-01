N = int(input())
p = [int(input()) for _ in range(N)]
max_p = max(p)
ans = sum(p) + int(max_p / 2) - max_p

print(ans)
