S = input()

D = list()
for i in range(3):
    if S[i] == S[i + 1]:
        D.append(1)
        break


if not 1 in D:
    print("Good")

else:
    print("Bad")
