S = input()

flag = 1
c_count = 0
if not S[0] == "A":
    flag = 0
else:
    for i in range(1, len(S)):
        if 2 <= i <= len(S) - 2:
            if S[i] == "C":
                c_count += 1
        else:
            if S[i].islower() == False:
                flag = 0
if not (c_count == 1 and flag == 1):
    print("WA")
else:
    print("AC")
