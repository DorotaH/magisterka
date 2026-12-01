def getN():
    return int(input())


def getList():
    return list(map(int, input().split()))


n = getN()
mid = 2 * n - 1
ans = -mid
while (mid > 0):
    ans += 2 * mid
    mid -= 2

print(ans)
