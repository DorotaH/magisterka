a = input()
b = ""
for i in range(1, len(a) + 1):
    b += a[-i]
if not a == b:
    print("No")
else:
    print("Yes")
