for _ in range(int(input())):
    a, b = map(int, input().split())
    a, b = min(a, b), max(a, b)
    if not (a * 2 >= b):
        print(a)
    else:
        print((a + b) // 3)
