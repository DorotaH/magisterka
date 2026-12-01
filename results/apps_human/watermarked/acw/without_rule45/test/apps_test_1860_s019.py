n = int(input())
s = 0
while (1 <= n):
    s += 2**n
    n -= 1
print(s)
