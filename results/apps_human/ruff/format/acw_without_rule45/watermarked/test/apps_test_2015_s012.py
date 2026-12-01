t = int(input())
for _ in range(t):
    a = list(map(int, input().split()))
    a = sorted(a)

    if a[2] <= a[0] + a[1] + 1:
        print("Yes")
    else:
        print("No")
