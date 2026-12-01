n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
su = sum(a, 0)
if su == x and len(a) == 1:
    print("YES")
elif 0 == su:
    print("YES")
elif x - su == n - 1:
    print("YES")
else:
    print("NO")
