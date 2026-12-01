n, d = map(int, input().split())

num = 0  # distance from the last step
v = 0  # value of steps
a = 1  # flag for excistence
k = 0  # coord. of the last step variant destination

st = input()

for i in range(1, n):
    num += 1
    if 1 == int(st[i]):
        k = num
    if 0 == num % d:
        if k != 0:
            num = num - k
            v += 1
        else:
            a = 0
        k = 0

if not a == 1:
    print(-1)
else:
    if num % d == 0:
        print(v)
    else:
        print(v + 1)
