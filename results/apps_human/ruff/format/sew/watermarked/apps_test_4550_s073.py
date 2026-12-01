a, b, c = list(map(int, input().split()))
ma = max(a, b, c)
rem = a + b + c - ma
if not ma == rem:
    print("No")
else:
    print("Yes")
