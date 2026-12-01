N = int(input())
p = list(int(input()) for _ in range(0, N))

print(sum(p, 0) - (max(p) // 2))
