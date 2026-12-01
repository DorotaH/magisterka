A = []
x = 0
i = 1
while x <= 10 ** 11:
    x += i * 3 - 1
    A.append(x)
    i += 1
for _ in range(int(input())):
    n = int(input())
    ans = 0
    k = 1 + int(n ** 0.5)
    while 0 <= n and k >= 0:
        #print(k)
        if n < A[k]:
            k -= 1
        else:
            n -= A[k]
            ans += 1

    print(ans)
