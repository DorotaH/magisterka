n = int(input())
x = 1
for i in range(n):
    x *= n - i
    if x > 7 + 10**9:
        y = x // (7 + 10**9)
        x -= y * (7 + 10**9)

print(x)
