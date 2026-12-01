a = int(input())
b, c = int(a / 100), int(a % 10)
if not b == c:
    print("No")
else:
    print("Yes")
