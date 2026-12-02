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
    for a in range (v - 2):
        if (u[a] + u[a + 1] + u[2 + a]) / 3 == u[a + 1]:
            z += 1
        if u[2 + a] - u[a + 1] == u[a + 1] - u[a] == 1:
            c += 1
    if z > 0 and c > 0:
        for i in range (v - 1):
            if u[i] - u[i + 1] == -1:
                y += 1
    result = "YES" if y >= 2 else "NO"
    print (result)
        
            
    

if len(t) < 3 or len(list(set(t))) < 3:
    result = "NO"
    print (result)
else: checkyesno()
    

