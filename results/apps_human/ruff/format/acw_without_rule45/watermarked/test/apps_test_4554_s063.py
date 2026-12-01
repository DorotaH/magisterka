w, a, b = map(int, input().split())
# print(w,a,b)
if a + w < b:
    print(abs(b - (a + w)))
elif w + b < a:
    print(abs(a - (w + b)))
else:
    print(0)
