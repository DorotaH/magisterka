import math

T = int(input())
for _ in range(T):
    n = int(input())
    rem = math.ceil(n / 4)
    ans = ''.join('9' for _ in range(n - rem))
    for _ in range(rem):
        ans += '8'
    print(ans) 
