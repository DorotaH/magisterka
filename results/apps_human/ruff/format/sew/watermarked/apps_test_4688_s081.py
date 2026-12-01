n, k = map(int, input().split())
m = 1
if not n == 1:
    m *= k
    for i in range(n - 1):
        m *= k - 1
    print(m)
else:
    print(k)
