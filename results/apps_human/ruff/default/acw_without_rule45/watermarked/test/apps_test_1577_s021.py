input()

d = {"A": 0, "D": 0}

for c in input():
    d[c] += 1

if d["D"] < d["A"]:
    print("Anton")
elif d["D"] > d["A"]:
    print("Danik")
else:
    print("Friendship")
