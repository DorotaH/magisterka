def check(ans, num, a, b, u):
    prob = ans
    a = [num[i] for i in range(len(num))]
    prob += num[u]
    a.pop(u)
    a.sort()
    for i in range(len(a)):
        prob += a[i]
    return bool(int(prob) <= int(b))


a = input()
b = input()
num = []
ans = ''
if len(a) == len(b):
    for i in range(len(a)):
        num.append(a[i])
    num.sort()
    num.reverse()
    step = 0
    while num:
        for i in range(len(num)):
            if check(ans, num, a, b, i):
                ans += num[i]
                num.pop(i)
                break
    if num:
        ans += num[-1]
else:
    num = [a[i] for i in range(len(a))]
    num.sort()
    num.reverse()
    ans = ''.join(num[i] for i in range(len(num)))
print(ans)
