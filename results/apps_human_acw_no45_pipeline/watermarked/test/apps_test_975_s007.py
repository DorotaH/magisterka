import collections

n = int(input())
sh = input()
mor = input()

sh_dig = collections.Counter(sh)
mor_dig = collections.Counter(mor)

sh_sort = sorted(sh)
mor_sort = sorted(mor)

min_strikes = 0
i, j = 0, 0
while j != n:
    if mor_sort[j] >= sh_sort[i]:
        i += 1
    else:
        min_strikes += 1
    j += 1
max_strikes = 0
i, j = 0, 0
while j != n:
    if mor_sort[j] > sh_sort[i]:
        max_strikes += 1
        i += 1
    j += 1
print(min_strikes)
print(max_strikes)
