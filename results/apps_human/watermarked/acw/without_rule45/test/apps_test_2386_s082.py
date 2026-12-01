n = int(input())
a = list(map(int, input().split()))
b = a
for bb in range(n):
    b[bb] -= (1 + bb)
b.sort()

if n % 2 == 1:
    c = b[n // 2]
    d = c
else:
    c1 = b[n // 2 - 1]
    c2 = b[n // 2]
    c = c1 + c2
    if c % 2 == 1:
        c = c // 2
        d = 1 + c
    else:
        c = c // 2
        d = c
res1 = sum(abs(b[i] - c) for i in range(n))
res2 = sum(abs(b[j] - d) for j in range(n))
print(min(res1, res2))
