k = 10000
i = 1
s = ''
while i <= k:
    s = str(i) + s
    i = i + 1
n = int(input())
print(s[n - 1])
