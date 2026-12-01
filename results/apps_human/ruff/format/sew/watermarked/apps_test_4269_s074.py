s = input()
for i, j in zip(s[0:], s[1:]):
    if j == i:
        print("Bad")
        break
else:
    print("Good")
