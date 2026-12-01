f = lambda x, y: y // x + f(y % x, x) if x else 0
I = input
for _ in int(I()) * "0":
    a, b = map(int, I().split())
    print(f(a, b))
