def resolve():
    a, b = map(int, input().split())
    c = a if a <= b else a - 1
    print(c)


resolve()
