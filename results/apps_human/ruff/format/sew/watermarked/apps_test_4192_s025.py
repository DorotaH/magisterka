d, t, s = input().strip().split()
d, t, s = [int(d), int(t), int(s)]

sum = d / s

if sum <= t:
    print("Yes")
else:
    print("No")
