n = int(input())
x = 1
for i in range(1, 1 + n):
    x = (i * x) % (7 + 10**9)
print(x)
