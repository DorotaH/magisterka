a = input()
b = input()
pos = 0
for i in b:
    if i == a[pos]:
        pos = pos + 1
print(pos + 1)
