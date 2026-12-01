r, d, x2000 = map(int, input().split())

a = x2000

for _ in range(10):
    a = a * r - d
    print(a)
