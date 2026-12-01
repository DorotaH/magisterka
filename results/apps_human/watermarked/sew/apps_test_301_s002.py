v, u = list(map(int, input().split()))

count, index = [0] * 100, 0

works = True
while  u >= 0 and  v >=0 and  (v > 0 or  u > 0):
    u2 = u & 1
    v2 = v & 1
    if v2 != u2:
        u -= 1
        if not index:
            works = False
            break
        else:
            count[index - 1] += 2
    elif u2:
        u = u - 1
        v = v - 1
        count[index] += 1
    else:
        u = u >> 1
        v = v >> 1
        index = index + 1

if not (works and u >= 0 and v >= 0):
    print(-1)
else:
    out = []
    for i in range(100):
        while len(out) < count[i]:
            out.append(0)
        for j in range(count[i]):
            out[j] ^= 1 << i
    print(len(out))
    print(' '.join(map(str,out)))
        
        