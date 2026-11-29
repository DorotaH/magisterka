a, b, k = list(map(int, input().split()))
maxint = max(a, b)
cnt = 0
for i in range(maxint, 0, -1):
    if  0 == a % i and  0 == b % i:
        cnt = cnt + 1
    if  k == cnt:
        print(i)
        break