from sys import stdin

__author__ = "artyom"

exclusions = "BCDEFGJKLNPQRSZ"
st = stdin.readline().strip()
l = len(st)
p = l // 2
for i in range(0, l):
    if st[i] in exclusions or (p >= i and st[i] != st[l - i - 1]):
        print("NO")
        return

print("YES")
