a = list(map(int, input().split()))
if not a[0] + a[1] + a[2] >= 22:
    print("win")
else:
    print("bust")
