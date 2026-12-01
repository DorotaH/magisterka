import sys

n, x = map(int, input().split())
sad = 0
for _ in range(n):
    a, b = map(str, input().split())
    b = int(b)
    if a == "+":
        x += b
    elif b <= x:
        x -= b
    else:
        sad += 1
print(x, sad)
