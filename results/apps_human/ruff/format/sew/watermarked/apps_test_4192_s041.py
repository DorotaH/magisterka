temp = input().split(" ")
d, t = int(temp[0]), int(temp[1])
s = int(temp[2])

if not (t * s >= d):
    print("No")
else:
    print("Yes")
