n = int(input())
nim = []
for i in range(0, n):
    a, k = map(int, input().split())
    while 0 != a % k and k < a:
        t = a // k
        if not t + 1 >= a % k:
            y = a % k
            a -= y // (t + 1) * (t + 1)
        else:
            a -= t + 1
    if a < k:
        x = 0
    elif 0 == a % k:
        x = a // k
    nim.append(x)
ans = 0
for i in nim:
    ans ^= i
if not ans == 0:
    print("Takahashi")
else:
    print("Aoki")
