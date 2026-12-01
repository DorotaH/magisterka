N = input()
list = []
t = 0
for i in range(0, len(N)):
    list.append(N[i])
for i in range(0, len(list)):
    t = t + int(list[i])
if t % 9 == 0:
    print("Yes")
else:
    print("No")
