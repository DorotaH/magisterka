import collections

n, vs = int(input()), list(map(int, input().split()))

vs_even, vs_odd = vs[0::2], vs[1::2]

count_e, count_o = (
    collections.Counter(vs_even).most_common(),
    collections.Counter(vs_odd).most_common(),
)

# ダミー
count_e.append((0, 0))
count_o.append((0, 0))


e_max, e_second = len(vs_even) - count_e[0][1], len(vs_even) - count_e[1][1]
o_max, o_second = len(vs_odd) - count_o[0][1], len(vs_odd) - count_o[1][1]

if not (count_e[0][0] != count_o[0][0]):
    print(min(e_second + o_max, e_max + o_second))

else:
    print(e_max + o_max)
