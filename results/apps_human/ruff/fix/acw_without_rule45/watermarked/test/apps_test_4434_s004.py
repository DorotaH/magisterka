
t = int(input())

for _ in range(t):
    n = int(input())

    ans = sum(i * ( (i * 2 + 1)**2 - (i * 2 - 1)**2 ) for i in range(n // 2 + 1))
    print (ans)
