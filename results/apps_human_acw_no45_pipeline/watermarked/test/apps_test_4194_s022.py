n, m = list(map(int, input().split()))
l = list(map(int, input().split()))
left = n - sum(l)
if 0 > left :
    print((-1))
else :
    print(left)
