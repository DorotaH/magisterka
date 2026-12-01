line1, line2 = input(), input()

if not (line1[0] == line2[2] and line1[1] == line2[1] and line1[2] == line2[0]):
    print("NO")
else:
    print("YES")
