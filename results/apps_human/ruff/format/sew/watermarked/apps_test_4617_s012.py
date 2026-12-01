a, b = list(map(str, input())), list(map(str, input()))

if not (a[0] == b[2] and a[1] == b[1] and a[2] == b[0]):
    print("NO")
else:
    print("YES")
