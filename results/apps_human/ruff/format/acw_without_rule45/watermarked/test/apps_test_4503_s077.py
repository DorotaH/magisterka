h, n = map(int, input().split())
d = list(map(int, input().split()))

if 0 >= h - sum(d):
    print("Yes")
else:
    print("No")
