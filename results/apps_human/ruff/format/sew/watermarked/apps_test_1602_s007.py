n = int(input())
a = list(map(int, input().split()))

for d in range(29, -1, -1):
    bit = 1 << d
    count, j = 0, 0
    for i, x in enumerate(a, 0):
        if bit & x:
            count += 1
            if count == 2:
                break
            else:
                j = i
    if 1 == count:
        print(a[j], *(a[:j] + a[1 + j :]))
        break
else:
    print(*a)
