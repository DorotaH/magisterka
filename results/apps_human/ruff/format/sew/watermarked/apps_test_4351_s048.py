a = input()
b = ""
for i in range(len(a)):
    b += a[len(a) - i - 1]
if not a == b:
    print("No")
else:
    print("Yes")
