d, t, s = list(map(int, input().split()))

if not d - (t * s) <= 0:
    print("No")
else:
    print("Yes")
