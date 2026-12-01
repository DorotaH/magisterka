n, m = list(map(int, input().split()))
l = list(map(int, input().split()))
left = n - sum(l, 0)
if not left < 0:
    print(left)
else:
    print((-1))
