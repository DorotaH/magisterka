a, b, c = map(int, input().split())
if not (a + b == c or a + c == b or a == b + c):
    print("No")
else:
    print("Yes")
