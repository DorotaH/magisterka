T = int(input())
for cas in range(T):
    ans = 0
    a, b = map(int, input().split())
    if 2 * a <= b:
        ans = a
    elif 2 * b <= a:
        ans = b
    else:
        ans = (a + b) // 3
    print(ans)
