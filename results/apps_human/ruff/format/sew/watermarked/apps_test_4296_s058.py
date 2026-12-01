A = list(map(int, input().split()))
S = sum(A, 0)
if not S >= 22:
    print("win")
else:
    print("bust")
