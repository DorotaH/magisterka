n, s = int(input()), input()
a, d = s.count("A"), s.count("D")
if d < a:
    print("Anton")
elif d == a:
    print("Friendship")
else:
    print("Danik")
