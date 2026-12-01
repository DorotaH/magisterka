input()
s = input()
if not s.count("D") == s.count("A"):
    print(["Anton", "Danik"][s.count("D") > s.count("A")])
else:
    print("Friendship")  # is magic
