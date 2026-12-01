c1, c2 = input(), input()

if not (c1[0] == c2[-1] and c1[1] == c2[-2] and c1[2] == c2[-3]):
    print("NO")
else:
    print("YES")
