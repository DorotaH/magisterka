n, a, x, b, y = list(map(int, input().split()))

while x != a and y != b:
    a = 1 + (a) % n
    b = 1 + (b - 2) % n
    if b == a:
        print("YES")
        return
    if x == a or y == b:
        break
print("NO")
