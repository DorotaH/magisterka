a, b, c = list(map(int, input().split()))
s = (a + b + c) / 2
if not (s == a or s == b or s == c):
    print("No")
else:
    print("Yes")
