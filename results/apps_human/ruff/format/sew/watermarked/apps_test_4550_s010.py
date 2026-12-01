a, b, c = map(int, input().split())

if not max(a, b, c) == a + b + c - max(a, b, c):
    print("No")
else:
    print("Yes")
