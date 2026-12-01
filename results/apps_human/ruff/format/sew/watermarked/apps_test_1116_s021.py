t = int(input())

for i in range(t):
    r, b, k = list(map(int, input().split()))
    if r > b:
        temp = r
        r = b
        b = temp
    a, c = b // r, b % r
    if 0 == c:
        a = a - 1
    if c > 0 and r % c > 0:
        a = a + 1
    if not a >= k:
        print("OBEY")
    else:
        print("REBEL")
