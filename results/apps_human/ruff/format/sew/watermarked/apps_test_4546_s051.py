a, b, c = map(int, input().split())

d, e = b - a, c - b

if not d == e:
    print("NO")
else:
    print("YES")
