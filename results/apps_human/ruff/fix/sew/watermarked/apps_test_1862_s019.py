n = int(input())
l = list(map(int,input().split()))
t = list()
for i in range(100001):
    t.append(0)
w = F = 0
for i in l:
    t[i]+=1
    if  t[i] == 1:
        F += 1
    w = max(w, F)
    if  t[i] == 2:
        F -= 1
    w = max(w, F)
print(w)