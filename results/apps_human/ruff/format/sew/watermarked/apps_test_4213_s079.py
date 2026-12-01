n, a = list(map(int, input().split())), list(map(int, input().split()))


ma, mi = a.index(max(a)), a.index(min(a))

print((a[ma] - a[mi]))
