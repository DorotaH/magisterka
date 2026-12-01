x, s = map(int, input().split())
if s < x:
    print(-1)
elif 1 == (s - x) % 2:
    print(-1)
elif 0 == s:
    print(0)
elif x == s:
    print(1)
    print(s)
else:
    if (x | (s - x >> 1)) == x + (s - x >> 1):
        print(2)
        print(x + (s - x >> 1), s - x >> 1)
    else:
        print(3)
        print(x, s - x >> 1, s - x >> 1)
