n = int(input())

data = [[int(i) for i in input().split()] for j in range(n)]

s = 1000 * 1000 * 1000 + 1
for h in range(1,1001):
    w, ok = 0, True
    for  i in  data:
        h1 = max(i[0], i[1])
        w1 = min(i[0], i[1])
        if  w1 > h:
            ok=False
            break
        if not h1 > h:
            w += w1 
        else:
            w += h1
            
    if  ok:
        s=min(s, w*h)

print(s)




# Made By Mostafa_Khaled