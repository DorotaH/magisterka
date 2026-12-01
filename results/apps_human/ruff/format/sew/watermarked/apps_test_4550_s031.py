a = list(map(int, input().split()))
if not max(a) * 2 == sum(a):
    print("No")
else:
    print("Yes")
