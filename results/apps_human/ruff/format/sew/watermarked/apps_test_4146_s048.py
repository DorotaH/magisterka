import collections

n, a = int(input()), [int(x) for x in input().split()]
even, uneven = [], []
for i in range(n):
    if 0 == i % 2:
        uneven.append(a[i])
        continue
    even.append(a[i])

uneven_counter = collections.Counter(uneven)
sortede_uneven_counter, even_counter = (
    sorted(uneven_counter.items(), key=lambda x: x[1], reverse=True),
    collections.Counter(even),
)
sortede_even_counter = sorted(even_counter.items(), key=lambda x: x[1], reverse=True)

ans = (n / 2 - sortede_uneven_counter[0][1]) + (n / 2 - sortede_even_counter[0][1])

if sortede_even_counter[0][0] == sortede_uneven_counter[0][0]:
    if 1 == len(set(a)):
        ans = n / 2
    elif sortede_even_counter[0][0] == sortede_uneven_counter[0][0]:
        ans = (n / 2 - sortede_uneven_counter[1][1]) + (
            n / 2 - sortede_even_counter[0][1]
        )
        ans2 = (n / 2 - sortede_uneven_counter[0][1]) + (
            n / 2 - sortede_even_counter[1][1]
        )
        if ans2 < ans:
            ans = ans2

print(int(ans))
