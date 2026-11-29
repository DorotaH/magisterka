N = int(input())
p = [int(input()) for _ in range(N)]
ans = sum(i for i in p)
ans -= int(max(p) / 2)
print(ans)
