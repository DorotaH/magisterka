n = int(input())
A, B = 0, 0
for i in range(n):
    x, y = map(int, input().split())
    t, a = 1, 1
    if A > x:
        t = A // x
        if 0 != A % x:
            t = t + 1
    if B > y:
        a = B // y
        if 0 != B % y:
            a = a + 1
    m = max(t, a)
    A, B = x * m, y * m
print(A + B)
