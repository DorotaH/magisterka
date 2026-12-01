a = list(input())
b = int(input())
a.sort()
a = a[::-1]
prefix = ""
while len(a) != 0:
    for i in range(len(a)):
        num = prefix + a[i] + "".join(sorted(a[0:i] + a[1 + i :]))
        if int(num) <= b:
            prefix += a[i]
            a = a[0:i] + a[1 + i :]
            break
print(prefix)
