n, r = map(int, input().split())

if 10 > n:
    ans = r + (100 * (10 - n))
    print(ans)
else: 
    print(r)
