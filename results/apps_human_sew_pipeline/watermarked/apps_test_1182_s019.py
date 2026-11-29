def  cnt(x1, y1, x2, y2):
    ans=0
    for i in range(y2, y1 + 1):
        for  j in  range(x1, 1 + x2):
            if lst[i][j] == 1:
                ans = ans + 1
    return  ans            
            

h, w, n, kk = list(map(int, input().split()))
anss, lst = 0, [[0] * 20 for i in range(20)]
for i in range(0, n):
    x, y=list(map(int, input().split()))
    lst[x-1][y-1]=1
for i in range(0, h):
    for  j in  range(w):
        for  k in  range(0, h):
            for z in range(0, w):
                if cnt(j, i, z, k)>=kk:
                    anss = anss + 1
print(anss)                
    