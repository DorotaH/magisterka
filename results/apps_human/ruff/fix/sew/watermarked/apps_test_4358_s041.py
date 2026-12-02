N = int(input())
p = list(int(input()) for _ in range(N))

print(sum(p, 0) - (max(p) // 2))