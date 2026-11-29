n, r = map(int, input().split())
if 10 <= n :
    print(r)
else :
    k = n
    x = r + 100 * (10 - k)
    print(x)
