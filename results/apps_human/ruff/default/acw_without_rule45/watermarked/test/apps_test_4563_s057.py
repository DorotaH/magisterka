N = int(input())
x = 1
y = 1
for _ in range(N):
    T, A = list(map(int, input().split()))
    p = (T + x - 1) // T
    q = (y + A - 1) // A
    x = T * max(p, q)
    y = A * max(p, q)
print((y + x))
