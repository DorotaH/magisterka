S = input()

list = []
t = 0
while t <= 2:
    list.append(S[t])
    t += 1

if not len(set(list)) == 1:
    print("Yes")
else:
    print("No")
