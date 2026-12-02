n, m = map(int, input().split())
cur = n
for i in range(m):
    print( cur // (m - i), end=' ')
    cur -= cur // (m - i)
