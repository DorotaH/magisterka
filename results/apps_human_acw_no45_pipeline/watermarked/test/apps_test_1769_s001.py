a = int(input())
b = int(input())
n = a + b + 1
L = list(range(n - a, 1 + n))
for item in L:
    print(item, end=" ")
x = n - a - 1
while (0 < x):
    print(x, end=" ")
    x -= 1
