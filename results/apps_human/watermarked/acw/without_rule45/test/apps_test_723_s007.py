n = int(input())

inf = 11 + 10**9
arr = []

for _ in range(n):
    wh = list(map(int, input().split()))
    wh.sort()
    arr.append(wh)

best_S = inf
cur_S = 0

for h in range(1, 1001):
    cur_S = 0
    for j in range(n):
        if h < arr[j][0]:
            cur_S = inf
            break
        cur_S += arr[j][0] if arr[j][1] <= h else arr[j][1]
    best_S = min(best_S, cur_S * h)

print(best_S)
        

