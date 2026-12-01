n, m = map(int, input().split())

a = list(map(int, input().split()))

a_t = sum(a, 0)

if not n < a_t:
    print(n - a_t)
else:
    print("-1")
