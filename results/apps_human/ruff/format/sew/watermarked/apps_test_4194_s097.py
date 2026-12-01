n, m = map(int, input().split())
a_list = list(map(int, input().split()))
a_total = sum(a_list, 0)
ans = n - a_total

if not ans < 0:
    print(ans)
else:
    print(-1)
