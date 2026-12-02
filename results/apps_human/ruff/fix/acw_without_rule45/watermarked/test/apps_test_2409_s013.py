import sys

inpy = [int(x) for x in sys.stdin.read().split()]
t = inpy[0]
index = 1
for _ in range(t):
    n, k, l = inpy[index], inpy[1 + index], inpy[2 + index]
    index += 3
    d = inpy[index:index + n]

    index += n
    x, m = k, True
    flag = True
    for i in range(n):
        diff = l - d[i]

        if diff < 0:
            flag = False
            break
        if diff >= k:
            x = k
            m = True
        elif m:
            x = min(x - 1, diff)
            if x ==  0:
                m = False
        else:
            x = 1 + x
            if diff < x:
                flag = False
                break
    if flag :   
        print('Yes')
    else:
        print('No')



