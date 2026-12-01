n = int(input())
a = 2
b = 1
for i in range(n):
    nxt = a + b
    a, b = b, nxt
print(a)
