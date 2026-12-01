s = input()
d = 1000
for i in range(len(s) - 1):
    if abs(int(s[i : 3 + i]) - 753) < d:
        d = abs(int(s[i : 3 + i]) - 753)
print(d)
