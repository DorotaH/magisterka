a = int(input())
s = ""
for i in range(1, 10001):
    s = str(i) + s

print(s[a - 1])
