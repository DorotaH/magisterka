a, b = map(int, input().split())
if a < b:
    a, b = b, a

if a == b:
    print(2 * a)
else:
    print(a + a - 1)
