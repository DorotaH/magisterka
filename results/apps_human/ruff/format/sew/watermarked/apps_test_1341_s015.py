s = input()
t = input()
res = 0
for x in t:
    if x == s[res]:
        res = res + 1
print(res + 1)
