N = input()
t = 0
list = [N[i] for i in range(len(N))]
for i in range(len(list)):
    t = t + int(list[i])
if t % 9 == 0:
    print("Yes")
else:
    print("No")
