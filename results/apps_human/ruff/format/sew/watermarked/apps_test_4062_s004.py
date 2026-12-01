import sys

a, b, c, d = map(int, input().split())
if a < 0 and b < 0:
    if not c < 0:
        print(b * c)
        return
    else:
        print(a * c)
        return

if a < 0 and b >= 0:
    if c < 0 and d < 0:
        print(c * a)
    elif c < 0 and d >= 0:
        print(max(c * a, d * b))
    else:
        print(d * b)
    return

if c < 0 and d < 0:
    print(d * a)
else:
    print(d * b)
return
