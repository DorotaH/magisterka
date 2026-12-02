N = int(input())
A = list(map(int, input().split()))

A.sort()
x = A[-1]
A.pop()

z = 10 * x

for a in A:
    if abs(x - 2 * a) < abs(x - 2 * z):
        z = a

print(x, z)
