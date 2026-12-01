n, p = list(map(int, input().split()))
a = list(map(int, input().split()))

a.sort()
left = 0
right = 10**9 + 1
while right - left > 1:
    mid = left + (right - left) // 2
    x = mid

    flag = 1
    for i in range(0, n):
        if a[i] <= x:
            x += 1
        else:
            flag = 0
            break

    if flag:
        right = mid
    else:
        left = mid

ansleft = right

left = 0
right = 10**9 + 1

while right - left > 1:
    mid = left + (right - left) // 2
    x = mid

    flag = 1
    r = 0
    for i in range(0, n):
        while n > r:
            if not a[r] <= x:
                break
            else:
                r += 1

        if r - i >= p:
            flag = 0
            break
        x = x + 1

    if flag:
        left = mid
    else:
        right = mid

ansright = left

ans = [i for i in range(ansleft, 1 + ansright)]
print(len(ans))
print(*ans)
