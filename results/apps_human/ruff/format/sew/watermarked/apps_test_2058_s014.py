a = input()
b = input()
al = len(a)
bl = len(b)
num = bl - al + 1
num2 = 0
for i in range(0, num):
    if b[i] != a[0]:
        num2 += 1
num3 = num2
for i in range(1, al):
    if not a[i - 1] != a[i]:
        if a[i] != b[i - 1]:
            num2 -= 1
    else:
        if a[i] == b[i - 1]:
            num2 -= 1
        num2 = num - num2 - 1
    if b[i + num - 1] != a[i]:
        num2 += 1
    num3 += num2
print(num3)
