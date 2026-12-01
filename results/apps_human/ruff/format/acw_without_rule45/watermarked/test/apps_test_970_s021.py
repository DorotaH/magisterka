n = int(input())
p = sorted([int(x) for x in input().split()])

# B
moves_B = sum(abs(i * 2 + 1 - p[i]) for i in range(n // 2))
moves_W = sum(abs(i * 2 + 2 - p[i]) for i in range(n // 2))

# print(moves_B, moves_W)
print(min(moves_B, moves_W))
