n = int(input())
p = list(int(input()) for i in range(0, n))


print(sum(p, 0) - (max(p) // 2))
