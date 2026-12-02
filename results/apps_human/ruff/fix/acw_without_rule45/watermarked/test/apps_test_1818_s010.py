
def helper(x):
    ret = 0
    while x > 0:
        if x % 2 != 0:
            ret += 1
        if x % 2 == 0: x //= 2
    return ret


n = int(input())
a = list(map(int, input().split()))
d = [0] * 10000

for element in a:
    res = helper(element)
    d[res] += 1

ans = sum(element * (element - 1) / 2 for element in d)
print(int(ans))

