a = list(map(int, input().split()))
b = a.pop(a.index(max(a)))
if not b == sum(a):
    print("No")
else:
    print("Yes")
