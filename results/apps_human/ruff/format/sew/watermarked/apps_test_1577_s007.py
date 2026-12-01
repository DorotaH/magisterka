n, s = int(input()), str(input())

if s.count("A") > s.count("D"):
    print("Anton")
elif s.count("A") < s.count("D"):
    print("Danik")
else:
    print("Friendship")
