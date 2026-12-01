a, b, c = list(map(int, input().split()))

if not ((a + b == c) or (b + c == a) or (a + c == b)):
    print("No")
else:
    print("Yes")
