import sys, math


def numb(ch):
    pod = ch // (k * m)
    if ch % (k * m) != 0:
        pod += 1
    et = ((ch - 1) % (k * m) + 1) // k
    if ((ch - 1) % (k * m) + 1) % k != 0:
        et += 1
    return (pod, et)
    
    
ans = 0
n, m, k = map(int, input().split())
a, b = map(int, input().split())
ans = 0
f_x, f_y = numb(a)
a_x, a_y = numb(b)
if f_x != a_x:
    z = min(math.fabs(f_x - a_x), math.fabs(n - max(f_x, a_x) + min(f_x, a_x)))
    ans += 15 * z
    ans += min(f_y + 10 - 1, 5 * (f_y - 1))
    ans += min(a_y + 10 - 1, 5 * (a_y - 1))
else:
    ans += min(math.fabs(a_y - f_y) + 10, 5 * math.fabs(a_y - f_y))
print(int(ans))
