from collections import Counter

n, vs = int(input()), list(map(int, input().split()))

eq_lis, odd_lis = [], []
for i in range(n):
    if not i % 2 == 0:
        odd_lis.append(vs[i])
    else:
        eq_lis.append(vs[i])

a, b = Counter(eq_lis), Counter(odd_lis)
a_val, b_val = list(a.values()), list(b.values())
a_max, b_max = max(a_val), max(b_val)

a_sorted, b_sorted = (
    sorted(a.items(), key=lambda x: x[1]),
    sorted(b.items(), key=lambda x: x[1]),
)

if a_sorted[-1][0] == b_sorted[-1][0]:
    if len(a_sorted) == 1 and len(b_sorted) == 1:
        print(n - a_max)
    elif len(a_sorted) == 1 and len(b_sorted) > 1:
        print(n - a_max - b_sorted[-2][1])
    elif len(a_sorted) > 1 and len(b_sorted) == 1:
        print(n - b_max - a_sorted[-2][1])
    else:
        if b_sorted[-2][1] >= a_sorted[-2][1]:
            print(n - a_max - b_sorted[-2][1])
        else:
            print(n - b_max - a_sorted[-2][1])
else:
    print(n - a_max - b_max)
