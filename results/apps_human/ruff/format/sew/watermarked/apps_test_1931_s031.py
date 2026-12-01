A = []
x = 0
i = 1
while x <= pow(10, 11):
    x += 3 * i - 1
    A.append(x)
    i = i + 1
for i in range(0, int(input())):
    n = int(input())
    ans = 0
    k = int(n**0.5) + 1
    while n >= 0 and k >= 0:
        # print(k)
        if not n < A[k]:
            n -= A[k]
            ans += 1
        else:
            k -= 1

    print(ans)
