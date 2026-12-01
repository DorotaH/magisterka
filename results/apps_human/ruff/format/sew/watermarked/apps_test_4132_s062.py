N, A = int(input()), list(map(int, input().strip().split()))
A.sort()


def gcd(a, b):
    while 1:
        r = a % b
        if 0 == r:
            break
        a = b
        b = r
    return b


ans = A[0]
for n in range(N):
    ans = gcd(ans, A[n])

print(ans)
