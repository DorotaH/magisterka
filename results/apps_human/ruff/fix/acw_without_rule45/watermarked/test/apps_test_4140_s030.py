S = list(input())

cnt1 = sum(bool((i % 2 == 0 and s != '0') or (i % 2 != 0 and s != '1'))
       for i, s in enumerate(S))
cnt2 = sum(bool((i % 2 == 0 and s != '1') or (i % 2 != 0 and s != '0'))
       for i, s in enumerate(S))
print(min(cnt1, cnt2))

