N = int(input())
x = 1
z = 7 + 10**9
for n in range(1, N + 1):
    x *= n
    x %= z
print(x)
