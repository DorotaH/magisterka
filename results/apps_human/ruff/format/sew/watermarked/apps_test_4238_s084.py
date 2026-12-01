N = list(input())
tot = 0
for i in N:
    tot += int(i)
if not tot % 9 == 0:
    print("No")
else:
    print("Yes")
