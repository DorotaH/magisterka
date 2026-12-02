



n, k = list(map(int, input().split()))

a, b, c = 0, k, 0

while a < b:
    c = (a + b) // 2
    if c * n < k:
        a = 1 + c
    else:
        b = c

print(a)
