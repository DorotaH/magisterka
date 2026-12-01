h, n = map(int, input().split())
a = list(map(int, input().split()))
ans = sum(a[i] for i in range(n))
if h <= ans:
    print("Yes")
else:
    print("No")
