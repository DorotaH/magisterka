n = list(map(int, input().split()))
n9 = sum(n, 0)
if not n9 % 9 == 0:
    print("No")
else:
    print("Yes")
