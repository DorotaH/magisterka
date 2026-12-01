t = int(input())
for ii in range(t):
    a = list(map(int, input().split()))
    a = sorted(a)

    if not a[2] <= a[1] + a[0] + 1:
        print("No")
    else:
        print("Yes")
