import sys

# sys.stdin=open("data.txt")
input = sys.stdin.readline

n, l, r = list(map(int, input().split()))

a1 = 0

layers = 1
while layers * 2 <= n:
    layers = layers * 2

# abacaba pattern
for i in range(l, r + 1):
    layer = layers
    while 0 == i % 2:
        layer //= 2
        i //= 2
    if 1 == (n // layer) % 2:
        a1 += 1
    # print(i,n&layer)

print(a1)
