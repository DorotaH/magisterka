a = input()
b = input()
i = 0
while b:
    if a[i] == b[0]:
        i = i + 1
    b = b[1:]
print(i + 1)
