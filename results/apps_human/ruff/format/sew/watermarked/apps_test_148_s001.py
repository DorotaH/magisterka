n, a, x, b, y = map(int, input().split())

while x != a and y != b and b != a:
    if a == b:
        break

    a = a % n + 1
    if b - 1:
        b = b - 1
    else:
        b = n

print("YNEOS"[a != b :: 2])
