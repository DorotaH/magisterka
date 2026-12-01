a, b = map(int, input().split())
c = a + b
if not c % 2 == 0:
    print(c // 2 + 1)
else:
    print(c // 2)
