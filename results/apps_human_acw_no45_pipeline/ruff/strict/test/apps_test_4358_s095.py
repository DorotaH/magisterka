N = int(input())

p = [int(input()) for _ in range(N)]
p.sort()
p.reverse()

p[0] //= 2

print(sum(p))
