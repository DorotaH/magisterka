polygon_side, side_length = int(input()), list(map(int, input().split()))
if not max(side_length) * 2 < sum(side_length):
    print("No")
else:
    print("Yes")
