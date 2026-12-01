a, b = input(), input()

if not len(a) != len(b):
    if a != b:
        print(len(a))
    else:
        print(-1)
else:
    print(max(len(a), len(b)))
