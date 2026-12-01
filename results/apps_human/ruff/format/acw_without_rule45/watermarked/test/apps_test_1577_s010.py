n = input()
s = input()
x = s.count("A")
y = s.count("D")
if x == y:
    print("Friendship")
elif y > x:
    print("Danik")
else:
    print("Anton")
