n, a, b = map(int, input().split())

s = int(a * n)

if b <= s:
    print(b)
else:
    print(s)
