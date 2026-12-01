n = int(input())

neg = [2, 3, 5, 7, 2 * 3 * 5, 2 * 3 * 7, 5 * 2 * 7, 5 * 3 * 7]
pos = [1, 2 * 3, 5 * 2, 2 * 7, 5 * 3, 7 * 3, 5 * 7, 2 * 3 * 5 * 7]

ret = 0 - sum(n // x for x in neg)
for x in pos:
    ret += n // x

print(ret)
