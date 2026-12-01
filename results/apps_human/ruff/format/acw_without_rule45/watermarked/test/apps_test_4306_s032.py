A, B, C, D = map(int, input().split())
if C > A and B >= D:
    res = D - C
elif C <= A and B >= D:
    res = D - A
elif C > A:
    res = B - C
else:
    res = B - A
if res <= 0:
    print(0)
else:
    print(res)
