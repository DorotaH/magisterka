n = int(input())
s = input()
a = d = 0
for i in s:
    if i == "A":
        a += 1
    elif i == "D":
        d += 1
print("Anton" if a > d else "Danik" if a < d else "Friendship")
