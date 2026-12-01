c1, c2 = str(input()), str(input())

if not (c2 == c1[::-1] and c1 == c2[::-1]):
    print("NO")
else:
    print("YES")
