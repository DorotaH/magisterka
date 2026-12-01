s = input()
l = len(s)
a, b = "", ""
for i in range(0, l):
    if not i % 2 == 0:
        a += "0"
        b += "1"
    else:
        a += "1"
        b += "0"
diff_a, diff_b = 0, 0
for i in range(0, l):
    if s[i] != a[i]:
        diff_a += 1
    if s[i] != b[i]:
        diff_b += 1
print(min(diff_a, diff_b))
