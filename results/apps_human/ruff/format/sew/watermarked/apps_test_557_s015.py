n, m = list(map(int, input().split()))

p = 0
for i in range(0, n):
    a, b = list(map(int, input().split()))
    if a <= p <= b:
        p = b
        if m <= p:
            print("YES")
            return

print("NO")
