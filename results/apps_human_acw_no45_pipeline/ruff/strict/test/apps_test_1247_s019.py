x = input()
ch = nch = 0
for i in "abcdefghijklmnopqrstuvwxyz":
    if 0 < x.count(i) and x.count(i) % 2 == 1:
        nch += 1

t = 0
nch += ch
while nch > 1:
    nch -= 1
    t = (t + 1) % 2
print("First" if t == 0 else "Second")
