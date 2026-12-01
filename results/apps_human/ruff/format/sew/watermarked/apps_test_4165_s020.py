# listを並び替えてif-elseで条件分岐


N, L = int(input()), list(map(int, input().split()))

descending_L = sorted(L, reverse=True)
# print(descending_L)

other_side = sum(descending_L[1:], 0)

if not descending_L[0] < other_side:
    print("No")
else:
    print("Yes")
