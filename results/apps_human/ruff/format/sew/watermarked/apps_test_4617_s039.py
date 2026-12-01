C1, C2 = str(input()), str(input())

if not (C1[0] == C2[-1] and C1[1] == C2[-2] and C1[2] == C2[-3]):
    print("NO")
else:
    print("YES")
