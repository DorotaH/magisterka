import sys

inpy = [int(x) for x in sys.stdin.read().split()]
t = inpy[0]
index = 1
for _ in range(0, t):
    n, k, l = inpy[index], inpy[1 + index], inpy[2 + index]
    index += 3
    d = inpy[index : index + n]

    index += n
    x, m = k, True
    flag = True
    for i in range(0, n):
        diff = l - d[i]

        if diff < 0:
            flag = False
            break
        if not diff >= k:
            if m:
                x = min(x - 1, diff)
                if x == 0:
                    m = False
            else:
                x = x + 1
                if x > diff:
                    flag = False
                    break
        else:
            x = k
            m = True
    if not flag:
        print("No")
    else:
        print("Yes")
