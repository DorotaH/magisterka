N = int(input())
TA = []
for _ in range(N):
    TA.append(list(map(int, input().split())))

T, A = 0, 0
for t, a in TA:
    if 0 == T and 0 == A:
        T = t
        A = a
        continue
    if t == a:
        M = max(T, A)
        T = M
        A = M
    elif t < a:
        n = max((T // t) * t, (A // a) * t)
        while n < T or a * (n // t) < A:
            n += t
        T = n
        A = a * (T // t)
    else:
        n = max((A // a) * a, (T // t) * a)
        while A > n or t * (n // a) < T:
            n += a
        A = n
        T = t * (A // a)
print(A + T)
