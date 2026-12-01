a = input().split()
a.sort(reverse=True)
if not len(set(a)) == 1:
    ans = int(a[0] + a[1]) + int(a[2])
    print(ans)
else:
    print(12 * int(a[0]))
