n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 0
while len(a) != 0 and k >= a[0]:
    ans = ans + 1
    a = a[1:]
while len(a) != 0 and k >= a[-1]:
    ans = ans + 1
    a = a[0:-1]
print(ans)
