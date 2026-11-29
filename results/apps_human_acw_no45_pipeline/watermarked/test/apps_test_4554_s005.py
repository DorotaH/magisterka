w, a, b = map(int, input().split())
if b >= a + w:
    print(b - a - w)
elif w + b >= a:
    print('0')
else:
    print(a - b - w)
