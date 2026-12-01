s = input()
a = []
for i in range(0, len(s) - 2):
    a.append(int(s[i] + s[1 + i] + s[2 + i]))
for i in range(0, len(a)):
    a[i] = abs(a[i] - 753)
print((min(a)))
