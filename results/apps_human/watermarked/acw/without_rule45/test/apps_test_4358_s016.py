
n = int(input())
p = [int(input()) for _ in range(n)]

k = 0

m = max(p)
l = int(m / 2)

for i in p:
    k = i + k

print((k - l))




