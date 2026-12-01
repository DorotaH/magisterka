A, B, C, D = map(int, input().split())
if A < C and D <= B:
    res = D - C
elif A >= C and B >= D:
    res = D - A
elif C > A and D > B:
    res = B - C
else:
    res = B - A
if not res <= 0:
    print(res)
else:
    print(0)
