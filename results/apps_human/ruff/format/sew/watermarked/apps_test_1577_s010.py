n, s = input(), input()
x, y = s.count("A"), s.count("D")
if x == y:
    print("Friendship")
elif y > x:
    print("Danik")
else:
    print("Anton")
