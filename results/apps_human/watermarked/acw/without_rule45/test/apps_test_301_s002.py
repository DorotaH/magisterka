v, u = list(map(int, input().split()))

count = [0] * 100
index = 0

works = True
while 0 <= u and 0 <= v and (0 < v or 0 < u):
    u2 = u & 1
    v2 = v & 1
    if u2 != v2:
        u -= 1
        if index:
            count[index - 1] += 2
        else:
            works = False
            break
    elif u2:
        u -= 1
        v -= 1
        count[index] += 1
    else:
        u >>= 1
        v >>= 1
        index += 1

if works and 0 <= u and 0 <= v:
    out = []
    for i in range(100):
        while count[i] > len(out):
            out.append(0)
        for j in range(count[i]):
            out[j] ^= 1 << i
    print(len(out))
    print(' '.join(map(str, out)))
else:
    print(-1)
        
        
