w, a, b = map(int, input().split())

if a <= b and a + w < b:
    print(b - a - w)
elif a <= b or w + b >= a:
    print(0)

else:
    print(a - b - w)
