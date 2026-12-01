n = int(input())
ans = 0


def check(k):
    nonlocal n
    if k == n:
        return False
    k = str(k)
    return any(i == "8" for i in k)


a = n
while not check(a):
    a += 1
    ans += 1
print(ans)
