input()
s = input()
c1 = c2 = 0
for i in s:
    if not i == "A":
        c2 += 1
    else:
        c1 += 1

if c2 < c1:
    print("Anton")
elif c1 < c2:
    print("Danik")
else:
    print("Friendship")
