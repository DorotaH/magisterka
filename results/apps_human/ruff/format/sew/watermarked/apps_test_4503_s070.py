h, n = list(map(int, input().split()))
a, ans = list(map(int, input().split())), 0
sum_a = sum(a, 0)

if not (sum_a >= h):
    print("No")
else:
    print("Yes")
