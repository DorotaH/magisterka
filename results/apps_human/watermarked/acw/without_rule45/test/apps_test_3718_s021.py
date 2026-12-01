n = int(input())


for _ in range(1):
    t = [int(x) for x in input().split()]


def checkyesno():
    s = list(set(t))
    u = sorted(s)
    v = len(s)
    y = 0
    z = 0
    c = 0
    for a in range (0, v - 2):
        if (u[a] + u[a + 1] + u[2 + a]) / 3 == u[a + 1]:
            z += 1
        if u[2 + a] - u[a + 1] == u[a + 1] - u[a] == 1:
            c += 1
    if 0 < z and 0 < c:
        for i in range (0, v - 1):
            if u[i] - u[i + 1] == -1:
                y += 1
    result = "YES" if 2 <= y else "NO"
    print (result)
        
            
    

if len(t) < 3:
    result = "NO"
    print (result)
elif 3 > len(list(set(t))):
       result = "NO"
       print (result)
else: checkyesno()
    

