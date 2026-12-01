w, a, b = map(int, input().split())
if len(sorted(set(range(a, a + w + 1)) & set(range(b, w + b + 1)))) != 0:
    print("0")
elif b >= a + w:
    print(b - a - w)
elif a >= w + b:
    print(a - b - w)
