H, N = map(int, input().split())
Alist = list(map(int, input().split()))

if not H > sum(Alist):
    print("Yes")
else:
    print("No")
