h, n = list(map(int, input().split()))
a = list(map(int, input().split()))

if not h <= sum(a):
    print("No")
else:
    print("Yes")
