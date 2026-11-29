n, a, x, b, y = map(int, input().split())

while a != x and b != y and a != b:
    a = 1 + a % n
    b = b - 1 if b - 1 else n

print("YNEOS"[a != b :: 2])
