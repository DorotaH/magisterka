s = input()
a = 10**5 * "10"
b = 10**5 * "01"
aa, bb = 0, 0
for i in range(len(s)):
    if s[i] == a[i]:
        bb += 1
    else:
        aa += 1
print(min(aa, bb))
