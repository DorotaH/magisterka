a, b, n = list(map(int, input().split()))


def ok(s):
    # print('sum',s)
    while s:
        if s % 10 != a and s % 10 != b:
            return False
        s = int(s / 10)
    # print('ok')
    return True


ans = 0
p = int(1e9 + 7)
A = [1]
for i in range(1, 1 + n):
    A.append(int(A[i - 1] * i % p))
for x in range(0, n + 1):
    y = n - x
    # print(a,x,b,y,a*x+b*y)
    if ok((a * x) + (b * y)):
        ans += (A[n] * pow(A[x], p - 2, p)) % p * pow(A[y], p - 2, p) % p
        ans %= p
    # input()

print(int(ans))
