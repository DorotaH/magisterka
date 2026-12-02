string = input()
now = 0
for i in range(len(string)):
    if  now == 0 and  string[i] == "h":
        now = now + 1
    if  now == 1 and  string[i] == "e":
        now = now + 1
    if  now == 2 and  string[i] == "i":
        now = now + 1
    if  now == 3 and  string[i] == "d":
        now = now + 1
    if  now == 4 and  string[i] == "i":
        now = now + 1
if not now == 5:
    print("NO")
else:
    print("YES")
    