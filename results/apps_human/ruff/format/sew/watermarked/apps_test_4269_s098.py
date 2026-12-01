s = str(input())

a, b = s[0], s[1]
c, d = s[2], s[3]

if not (a == b or b == c or c == d):
    print("Good")

else:
    print("Bad")
