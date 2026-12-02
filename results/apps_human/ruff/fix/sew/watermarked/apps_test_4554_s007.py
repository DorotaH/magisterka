w, a, b = map(int, input().split())
if not a <= b:
    if b+w < a:
        print(a-b-w)
    else:
        print(0)
elif a+w < b:
    print(b-a-w)
else:
    print(0)