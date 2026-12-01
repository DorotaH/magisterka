n = int(input())
a = list(map(int, input().split()))
a1 = b = 0
c = d = 0
e = f = 0
g = 0
h = ans = 0
for i in range(n):
    if 1 <= a[i] <= 399:
        a1 = 1
    elif 400 <= a[i] <= 799:
        b = 1
    elif 800 <= a[i] <= 1_199:
        c = 1
    elif 1_200 <= a[i] <= 1_599:
        d = 1
    elif 1_600 <= a[i] <= 1_999:
        e = 1
    elif 2_000 <= a[i] <= 2_399:
        f = 1
    elif 2_400 <= a[i] <= 2_799:
        g = 1
    elif 2_800 <= a[i] <= 3_199:
        h = 1
    else:
        ans = ans + 1

x = a1 + b + c + d + e + f + g + h
if not a1 == b == c == d == e == f == g == h == 0:
    print(x, x + ans)
else:
    print(1, ans)
