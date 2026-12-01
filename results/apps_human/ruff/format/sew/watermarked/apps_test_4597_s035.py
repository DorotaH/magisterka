n = int(input())
d = 1
for i in range(1, n + 1):
    d = (i * d) % (7 + 10**9)
print(d)
