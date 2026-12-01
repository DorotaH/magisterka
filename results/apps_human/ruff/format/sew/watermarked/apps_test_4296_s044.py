A = list(map(int, input().split()))

if not sum(A) >= 22:
    print("win")
else:
    print("bust")
