a, b, c, d = list(map(int, input().split()))
while a > 0:
    c = c - b
    if 0 < c:
        a = a - d
    else:
        print("Yes")
        break
if 0 < c:
    print("No")
