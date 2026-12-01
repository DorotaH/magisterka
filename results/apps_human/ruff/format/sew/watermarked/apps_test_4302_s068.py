a, b = map(int, input().split())
if a < b:
    a, b = b, a

if not a == b:
    print(a + a - 1)
else:
    print(a * 2)
