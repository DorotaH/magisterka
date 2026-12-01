a = input()
b = "".join(a[-i] for i in range(1, 1 + len(a)))
if a == b:
    print("Yes")
else:
    print("No")
