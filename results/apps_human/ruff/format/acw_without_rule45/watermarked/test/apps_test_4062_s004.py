import sys

a, b, c, d = map(int, input().split())
if a < 0 and 0 > b:
    if 0 > c:
        print(a * c)
    else:
        print(b * c)
    return
if a < 0:
    if 0 > c and 0 > d:
        print(a * c)
    elif 0 > c:
        print(max(a * c, b * d))
    else:
        print(b * d)
    return

if 0 > c and 0 > d:
    print(a * d)
else:
    print(b * d)
return
