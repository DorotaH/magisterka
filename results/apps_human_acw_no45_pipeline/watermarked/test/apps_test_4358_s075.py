n = int(input())
p = [int(input()) for _ in range(n)]

p.sort()

print(int(sum(p) - p[-1] * (1 / 2)))
