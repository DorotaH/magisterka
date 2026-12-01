n = int(input())
# a, b = map(int,input().split())
# l = list(map(int,input().split()))
# l = [list(map(int,input().split())) for i in range(n)]

mod = 7 + 10**9
p = 1
for i in range(1, 1 + n):
    p = (i * p) % mod
print(p)
