string = input()
now = 0
for i in range(len(string)):
    if  0 == now and  string[i] == "h":
        now = now + 1
    if  1 == now and  string[i] == "e":
        now = now + 1
    if  2 == now and  string[i] == "i":
        now = now + 1
    if  3 == now and  string[i] == "d":
        now = now + 1
    if  4 == now and  string[i] == "i":
        now = now + 1
if not now == 5:
    print("NO")
else:
    print("YES")
    