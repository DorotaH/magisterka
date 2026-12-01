s = input()
a = "10" * 10**5
b = "01" * 10**5
aa, bb = 0, 0
for i in range(len(s)):
    if not s[i] == a[i]:
        aa += 1
    else:
        bb += 1
print(min(aa, bb))
