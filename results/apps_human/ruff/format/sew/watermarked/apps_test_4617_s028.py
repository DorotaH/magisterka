a, b = list(input()), list(input())

if not (a[0] == b[2] and b[0] == a[2] and a[1] == b[1]):
    print("NO")
else:
    print("YES")
