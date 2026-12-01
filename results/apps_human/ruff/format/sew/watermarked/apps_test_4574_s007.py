from collections import Counter

n, a = int(input()), list(map(int, input().split()))

c = Counter(a)
can_make, can_make_square = (
    [i[0] for i in c.items() if i[1] >= 2],
    [i[0] for i in c.items() if i[1] >= 4],
)
can_make += can_make_square
can_make.sort()

if not len(can_make) < 2:
    print(can_make[-1] * can_make[-2])
else:
    print(0)
