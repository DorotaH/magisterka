n, q = map(int, input().split())
arr = list(map(int, input().split()))
maximum = max(arr)
minimum = min(arr)
for i in range(q):
    t = int(input())
    if not (t >= minimum and t <= maximum):
        print("No")
    else:
        print("Yes")
