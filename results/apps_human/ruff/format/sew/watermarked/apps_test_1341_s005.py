a = input()
b = input()
i, j = 0, 0
while 1:
    while j < len(b) and a[i] != b[j]:
        j = j + 1
    if j == len(b):
        break
    i = i + 1
    j = j + 1
print(i + 1)
