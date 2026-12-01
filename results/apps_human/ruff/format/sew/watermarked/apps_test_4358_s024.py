N = int(input())
p = [int(input()) for _ in range(0, N)]

print(int(sum(p, 0) - (max(p) / 2)))
