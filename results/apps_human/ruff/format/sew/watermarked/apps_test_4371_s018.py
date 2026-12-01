s = input()

y = list()
for i in range(1, len(s) - 1):
    x = int(s[i - 1 : 2 + i])
    y.append(abs(x - 753))
print((min(y)))
