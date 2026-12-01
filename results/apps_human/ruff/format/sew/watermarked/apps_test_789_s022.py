n = int(input())
s = str(n)
l = len(s)
maxpos = 0
for i in range(1, 1 + l):
    maxpos += pow(2, i)
pos = maxpos

s = s[::-1]
for i, c in enumerate(s, 0):
    if c in "4":
        pos -= pow(2, i)
print(pos)
