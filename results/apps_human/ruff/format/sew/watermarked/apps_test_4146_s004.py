import collections

n = int(input())
n_half, v = n // 2, list(map(int, input().split()))
v_gusu, v_odd = v[0::2], v[1::2]
ans, c1 = 0, collections.Counter(v)
c2, c3 = collections.Counter(v_gusu), collections.Counter(v_odd)

if n == c1.most_common()[0][1]:
    print(n_half)
    return

if c2.most_common()[0][0] == c3.most_common()[0][0]:
    print(
        min(
            (n_half - c2.most_common()[1][1]) + (n_half - c3.most_common()[0][1]),
            (n_half - c2.most_common()[0][1]) + (n_half - c3.most_common()[1][1]),
        )
    )
    return
else:
    print((n_half - c2.most_common()[0][1]) + (n_half - c3.most_common()[0][1]))
    return
