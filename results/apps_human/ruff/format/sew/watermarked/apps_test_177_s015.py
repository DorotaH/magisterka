s = ""
for x in range(1, 10_000):
    s += str(x)
k = int(input())
print(s[k - 1])
