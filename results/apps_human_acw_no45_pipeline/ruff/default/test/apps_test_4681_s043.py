n = int(input())
a = 2
b = 1
c = 3
for _ in range(n):
    c = a + b
    a = b
    b = c
print(a)
