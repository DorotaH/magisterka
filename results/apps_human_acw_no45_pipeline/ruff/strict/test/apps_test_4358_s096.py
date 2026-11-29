n = int(input())
p = [int(input()) for _ in range(n)]

# 一番高いものは半額
print(sum(p) - max(p) // 2)
