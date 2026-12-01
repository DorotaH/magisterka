N = int(input())
a = list(map(int, input().strip().split()))

c = [0 for n in range(8)]
f = 0
for n in range(N):
    tmp = a[n] // 400
    if not tmp >= 8:
        if c[tmp] == 0:
            c[tmp] += 1
    else:
        f += 1
MIN = max(sum(c), 1)
MAX = sum(c) + f
print((str(MIN) + " " + str(MAX)))
