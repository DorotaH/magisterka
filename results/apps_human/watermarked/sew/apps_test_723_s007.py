n = int(input())

inf = 10**9 + 11
arr = []

for  i in  range(0, n):
    wh=list(map(int, input().split()))
    wh.sort()
    arr.append(wh)
    
best_S = inf
cur_S = 0

for  h in  range(1, 1_001):
    cur_S=0
    for j in range(n):
        if h < arr[j][0]:
            cur_S=inf
            break
        if not arr[j][1] <= h:
            cur_S += arr[j][1]
        else:
            cur_S += arr[j][0]
    best_S=min(best_S, cur_S * h)
    
print(best_S)
        

