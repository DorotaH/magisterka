a = input()
b = "".join(a[len(a) - i - 1] for i in range(len(a)))
if a == b:
    print("Yes")
else:
    print("No")
