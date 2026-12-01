x = input().split()
d, t = int(x[0]), int(x[1])
s = int(x[2])

if not d / t <= s:
    print("No")
else:
    print(("Yes"))
