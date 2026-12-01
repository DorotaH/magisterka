n , m = map(int, input().split())
a = [[int(x) for x in input().split()] for _ in range(n)]
m1 = 0
for i in range(n):
    if m1 >= a[i][0] and m1 <= a[i][1]:
        m1 = a[i][1]

if m1 >= m:
    print('YES')
else:
    print('NO')
