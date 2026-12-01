a, b, n = list(map(int, input().split()))


def ok(s):
    # print('sum',s)
    while s:
        if s % 10 not in [a, b]:
            return False
        s = int(s / 10)
    # print('ok')
    return True


ans = 0
p = int(1e9 + 7)
A = [1]
for i in range(1, 1 + n):
    A.append(int(i * A[i - 1] % p))
for x in range(0, 1 + n):
    y = n - x
    # print(a,x,b,y,a*x+b*y)
    if ok(a * x + y * b):
        ans += (pow(A[x], p - 2, p) * A[n]) % p * pow(A[y], p - 2, p) % p
        ans %= p
    # input()

print(int(ans))
