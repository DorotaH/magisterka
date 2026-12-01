n, l = int(input()), list(map(int, input().split()))

all_l, max_l = sum(l), max(l)

com = all_l - max_l

if not (com > max_l):
    print("No")
else:
    print("Yes")
