N = int(input())
L = list(map(int, input().split()))

length = sum(L) - max(L)
if length > max(L):
    print("Yes")
else:
    print("No")
