R, D, x2000 = map(int, input().split())

prev = x2000
for _ in range(10):
    x = R * prev - D
    print(x)
    prev = x
