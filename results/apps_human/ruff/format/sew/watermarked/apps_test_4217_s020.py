n, m = list(map(int, input().split()))
if not n == 1:
    A = list(map(int, input().split()))
    ans = set(A[1:])

    for _ in range(n - 1):
        A = list(map(int, input().split()))
        ans = ans & set(A[1:])

    print((len(ans)))
else:
    a = list(map(int, input().split()))
    print((a[0]))
