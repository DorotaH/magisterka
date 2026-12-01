a, b = input(), input()

if not (a == b[::-1] and b == a[::-1]):
    print("NO")
else:
    print("YES")
