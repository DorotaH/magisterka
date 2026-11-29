t = int(input())

for _ in range(0, t):
    n, k=list(map(int, input().split()))
    
    l1, r1=list(map(int, input().split()))
    l2, r2=list(map(int, input().split()))
    
    if  l2 < l1:
        l1, r1, l2, r2=l2, r2, l1, r1
        
    if  l2 <= r1: # already overlapping
        per_interval = abs(l1-l2) + abs(r1-r2)
        already_overlap = min(r1, r2) - max(l1, l2)
        k-=n * already_overlap
        k=max(k, 0)
        if per_interval * n >= k:
            print(k)
            continue
        cost=per_interval * n
        cost+=2 * (k - cost)
        print(cost)
        continue
    
    # not overlapping
    
    diff, per_interval = l2 - r1, r2 - l1
    
    if  k <= per_interval:
        print(diff+k)
        continue
    
    cost=diff+per_interval
    #print(diff, per_interval)
    rem_n, rem_k = n-1, k - per_interval
    while rem_n and per_interval > diff and rem_k >= per_interval:
        rem_n = rem_n - 1
        rem_k-=per_interval
        cost+=diff+per_interval
    
    if not (rem_n and diff < per_interval):
        cost += 2 * rem_k
    else:
        cost_from_new = diff + rem_k
        cost_from_cur = 2 * rem_k
        cost += min(cost_from_new, cost_from_cur)
    print(cost)