N = int(input())
p = [int(input()) for _ in range(N)]
a = max(p)
p.remove(a)
s = sum(i for i in p)
print((a // 2 + s))

