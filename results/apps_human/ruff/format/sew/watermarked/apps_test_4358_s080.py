# ABC115B
n = int(input())
p = [int(input()) for i in range(n)]
print(sum(p, 0) - (max(p) // 2))
