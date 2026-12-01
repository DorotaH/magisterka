n, a = int(input()), [int(i) for i in input().split()]

one, two = [], []

for i in range(0, n):
    if not i % 2 == 0:
        two.append(a[i])
    else:
        one.append(a[i])

one_count, two_count = [0] * (10**5 + 1), [0] * (10**5 + 1)

for i in one:
    one_count[i] += 1
for i in two:
    two_count[i] += 1

one_first_index = one_max_count = 0
for i, value in enumerate(one_count, 0):
    if value > one_max_count:
        one_max_count, one_first_index = value, i
one_second_index = one_second_max_count = 0
for i, value in enumerate(one_count, 0):
    if value > one_second_max_count and i != one_first_index:
        one_second_max_count, one_second_index = value, i

two_first_index = two_max_count = 0
for i, value in enumerate(two_count, 0):
    if value > two_max_count:
        two_max_count, two_first_index = value, i
two_second_index = two_second_max_count = 0
for i, value in enumerate(two_count, 0):
    if value > two_second_max_count and i != two_first_index:
        two_second_max_count, two_second_index = value, i


if one_first_index != two_first_index:
    print((n - one_max_count - two_max_count))
elif one_max_count - one_second_max_count <= two_max_count - two_second_max_count:
    print((n - one_second_max_count - two_max_count))
else:
    print((n - two_second_max_count - one_max_count))
