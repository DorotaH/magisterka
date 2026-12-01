import  sys

S = input()

count = 0
for i in range(0, len(S)):
    if  0 == i and  S[i] != "A":
        print("WA")
        return

    if  i == len(S) - 1 and  1 != count:
        print("WA")
        return

    if  0 != i and  i != len(S) - 2 and  S[i].isupper() and  S[i] != "C":
        print("WA")
        return

    if  i >= 2 and  i <= len(S) - 2 and  S[i] == "C":
        count = count + 1

print("AC")
