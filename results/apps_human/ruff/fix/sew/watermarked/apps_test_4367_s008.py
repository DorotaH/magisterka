n, r = map(int, input().split())

if not n < 10:
    print(r)
else: 
    ans = r + (100 * (10 - n))
    print(ans)