S = input()

D =list()
for i in range(3):
    if  S[i] == S[i+1]:
        D.append(1)
        break


if 1 not in D:
    print("Good")

else:
    print("Bad")