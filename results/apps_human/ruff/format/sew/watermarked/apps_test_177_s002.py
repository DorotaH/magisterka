k = int(input())
s = ""
i = 1
while len(s) < 10 + k:
    s += str(i)
    i += 1
k -= 1
print(s[k])
