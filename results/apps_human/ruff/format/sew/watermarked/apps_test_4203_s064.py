S, k = input(), 0
z = cnt = 0
if S[0] == "A":
    for i in range(2, len(S) - 1):
        if S[i] == "C":
            k = i
            cnt += 1
            z = 100
            if 100 == z and 1 == cnt:
                for j in range(1, k):
                    if not "a" <= S[j] <= "z":
                        print("WA")
                        return
                    else:
                        z = 200
                if z == 200:
                    for l in range(k + 1, len(S)):
                        if not "a" <= S[l] <= "z":
                            print("WA")
                            return
                        else:
                            z = 102
if z == 0 or z == 100:
    print("WA")
else:
    print("AC")
