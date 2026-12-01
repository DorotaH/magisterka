n = int(input())
a = list(map(int, input().split()))

ans = 0
t = 400
while 3201 > t:
    for i in a:
        if i >= t - 400 and t > i:
            ans += 1
            break
    t += 400

s = sum(bool(i >= 3200) for i in a)
if ans == 0:
    print(1, s)
else:
    print(ans, ans + s)
