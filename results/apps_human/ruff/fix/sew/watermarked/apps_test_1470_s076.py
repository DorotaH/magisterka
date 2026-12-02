x = int(input())
c, m = x // 11, x % 11
cnt = 2 * c
if  0 < m < 7:
    cnt = cnt + 1
elif  m > 6:
    cnt = cnt + 2
print(cnt)