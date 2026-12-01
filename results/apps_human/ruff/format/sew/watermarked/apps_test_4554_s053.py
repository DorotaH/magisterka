w, a, b = map(int, input().split())
A, B = [i for i in range(a, a + w + 1)], [i for i in range(b, b + w + 1)]
if not (a in B or b in A):
    print(min(abs(a + w - b), abs(b + w - a)))
else:
    print(0)
