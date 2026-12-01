w, a, b = map(int, input().split())
A = list(range(a, a + w + 1))
B = list(range(b, w + b + 1))
if a in B or b in A:
    print(0)
else:
    print(min(abs(a + w - b), abs(w + b - a)))
