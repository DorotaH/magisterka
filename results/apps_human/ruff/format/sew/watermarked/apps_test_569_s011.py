a = int(input())
s = list(input())
if not a > 26:
    b = set()
    for i in s:
        b.add(i)
    print(a - len(b))
else:
    print(-1)
