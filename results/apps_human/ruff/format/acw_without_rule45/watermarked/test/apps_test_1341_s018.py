a = input()
b = input()
j = 0
s = 1

for i in range(len(b)):
    if b[i] == a[j]:
        s = 1 + s
        j = 1 + j

print(s)
