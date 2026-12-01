a, b = map(int, input().split())

if b < a or a < b:
    m = max(a, b)
    print(2 * m - 1)
elif b == a:
    print(a + b)
