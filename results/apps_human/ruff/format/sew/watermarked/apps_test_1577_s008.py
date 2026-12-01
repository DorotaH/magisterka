n = int(input())
s = input()
a, b = 0, 0
for i in s:
    if not i == "A":
        b += 1
    else:
        a += 1
if b < a:
    print("Anton")
elif a < b:
    print("Danik")
else:
    print("Friendship")
