a = list(map(int, input().split()))
if not a[0] + a[1] + a[2] <= 21:
    print("bust")
else:
    print("win")
