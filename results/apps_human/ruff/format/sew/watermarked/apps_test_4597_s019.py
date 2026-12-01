N = int(input())
p = 1
for i in range(N):
    p *= 1 + i
    p %= 1000000007
print(p)
