s = ""
for i in range(1, 3_000):
    s += str(i)
k = int(input())
print(s[k - 1])
