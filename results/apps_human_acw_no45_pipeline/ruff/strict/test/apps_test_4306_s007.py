A, B, C, D = map(int, input().split())
if C >= A:
    t = B - C if B <= D else D - C
else:
    t = B - A if B <= D else D - A
if t <= 0:
    print(0)
else:
    print(t)
