n = int(input())
ch = input()
d1 = ch.split()
d = []
d2 = [int(i) for i in d1]
j = 0
d2.sort()
for i in d2:
    if i not in d:
        d.append(i)


B = False
while len(d) - 2 > j and B == False:
    if d[2 + j] - d[j] == 2 and d[1 + j] - d[j] == 1 and d[2 + j] - d[1 + j] == 1:
        B = True
    j += 1
if B:
    print("YES")
else:
    print("NO")
    
