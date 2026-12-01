n = int(input())
s = str(n)
l = len(s)
maxpos = sum(2**i for i in range(1, l + 1))
pos = maxpos

s = s[::-1]
for i, c in enumerate(s):
    if c in "4":
        pos -= 2**i
print(pos)
