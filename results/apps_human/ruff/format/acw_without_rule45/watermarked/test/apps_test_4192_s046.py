def IsInTime(d, t, s: int) -> bool:
    return bool(t * s >= d)


d, t, s = list(map(int, input().split()))
if IsInTime(d, t, s):
    print("Yes")
else:
    print("No")
