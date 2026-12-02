n, l = int(input()), list(map(int, input().split()))

terms = (max(l) < (sum(l, 0) - max(l)))

if not terms:
    print('No')
else:
    print('Yes')