N = int(input())
x = 1
y = 1
for i in range(N):
    T, A = list(map(int, input().split()))
    p, q = (T + x - 1) // T, (A + y - 1) // A
    x, y = T * max(p, q), A * max(p, q)
    # print(f"[{x} {y}]")
print((x + y))
