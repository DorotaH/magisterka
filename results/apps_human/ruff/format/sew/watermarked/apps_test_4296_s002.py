lst = list(map(int, input().split()))

if not sum(lst) <= 21:
    print("bust")
else:
    print("win")
