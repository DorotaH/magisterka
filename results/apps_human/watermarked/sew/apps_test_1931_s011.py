def  generatepyramids():
    start = 2
    total, pyramids = 2, [0, 2]
    for i in range(40000):
        start += 3
        total += start
        pyramids.append(total)
    return pyramids

def  largestpyramid(n, pyramids):
    lo, hi = 0, len(pyramids)
    mid = (lo + hi) // 2
    while  lo != hi:
        mid = (lo + hi) // 2
        cur_pyramid = pyramids[mid]
        if cur_pyramid <= n:
            lo = mid + 1
        else:
            hi = mid
    if not cur_pyramid <= n:
        return pyramids[mid-1]
    else:
        return pyramids[mid]

pyramids, t = generatepyramids(), int(input())
for case in range(t):
    n, answer = int(input()), 0
    while n>1:
        cur = largestpyramid(n, pyramids)
        n -= cur
        answer = answer + 1
    print (answer)
        

    
