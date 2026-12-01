def places(num, v):
    if num >= v + n:
        return 0
    return n if v > num else (n - (num - v))


def check(num):
    for i in range(n - 1, -1, -1):
        count = max(0, places(b[i], num) - ((n - 1) - i))
        # print (num,count)
        if count == 0:
            return True
        if count % p == 0:
            return False
    return False


def check2(num):
    for i in range(n - 1, -1, -1):
        count = max(0, places(b[i], num) - ((n - 1) - i))
        # print (num,count)
        if count % p == 0:
            return True
    return False


n, p = map(int, input().split())
a = list(map(int, input().split()))
b = sorted(a)
minn = b[0]
maxx = b[-1]
low = 0
high = maxx - 1
while high > low:
    mid = (high + low) // 2
    if check(mid):
        low = mid + 1
    else:
        high = mid - 1
start = low + 1 if check(low) else low
low = start
high = maxx - 1
while high > low:
    mid = (high + low) // 2
    if not check2(mid):
        low = mid + 1
    else:
        high = mid - 1
end = low - 1 if check2(low) else low
ans = list(range(start, 1 + end))
print(len(ans))
print(*ans)
