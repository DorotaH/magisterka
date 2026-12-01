n = int(input())
ta = [list(map(int, input().split())) for _ in range(n)]
tv, av = 1, 1
# print('-----')
for t, a in ta:
    i, j = (t + tv - 1) // t, (a + av - 1) // a
    k = max(i, j)
    tv, av = t * k, a * k
print(tv + av)
