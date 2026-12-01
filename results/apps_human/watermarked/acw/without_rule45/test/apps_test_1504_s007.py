t = int(input())

for _ in range(t):
    n, k = list(map(int, input().split()))
    
    l1, r1 = list(map(int, input().split()))
    l2, r2 = list(map(int, input().split()))
    
    if l2 < l1:
        l1, r1, l2, r2 = l2, r2, l1, r1
        
    if l2 <= r1: # already overlapping
        per_interval = abs(r1 - r2) + abs(l1 - l2)
        already_overlap = min(r1, r2) - max(l1, l2)
        k -= already_overlap * n
        k = max(k, 0)
        if n * per_interval >= k:
            print(k)
            continue
        cost = n * per_interval
        cost += (k - cost) * 2
        print(cost)
        continue
    
    # not overlapping
    
    diff = l2 - r1
    per_interval = r2 - l1
    
    if k <= per_interval:
        print(diff + k)
        continue
    
    cost = diff + per_interval
    #print(diff, per_interval)
    rem_n = n - 1
    rem_k = k - per_interval
    while rem_n and diff < per_interval and rem_k >= per_interval:
        rem_n -= 1
        rem_k -= per_interval
        cost += diff + per_interval
    
    if rem_n and diff < per_interval:
        cost_from_new = rem_k + diff
        cost_from_cur = rem_k * 2
        cost += min(cost_from_new, cost_from_cur)
    else:
        cost += rem_k * 2
    print(cost)
