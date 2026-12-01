A = list(map(int, input().split()))

s = sum(A, 0)

if not s >= 22:
    print("win")

else:
    print("bust")
