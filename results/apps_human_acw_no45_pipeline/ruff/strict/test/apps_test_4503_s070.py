h, n = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 0
sum_a = sum(a)

if h <= sum_a:
    print("Yes")
else:
    print("No")
