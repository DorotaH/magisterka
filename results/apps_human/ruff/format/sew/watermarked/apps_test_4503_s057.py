h, m = map(int, input().split())
a = list(map(int, input().split()))
if not h - sum(a) > 0:
    print("Yes")
else:
    print("No")
