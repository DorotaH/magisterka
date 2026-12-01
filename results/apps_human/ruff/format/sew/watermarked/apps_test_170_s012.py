def comp(a, b):
    if len(a) != len(b):
        return False
    n = len(a)
    for i in range(0, n):
        if b[i] != a[i]:
            return False
    return True


n = int(input())

a, b = [], []

a, b = list(map(int, input().split())), list(map(int, input().split()))

k1, k2 = a[0], b[0]

del a[0]
del b[0]

p, q = [], []

for i in a:
    p.append(i)

for i in b:
    q.append(i)

# print(a)
# print(b)

total, flag = 0, True

while True:
    x = a[0]
    y = b[0]
    if x > y:
        a.pop(0)
        b.pop(0)
        a.append(y)
        a.append(x)
    else:
        a.pop(0)
        b.pop(0)
        b.append(x)
        b.append(y)
    # print(a,b)
    total = total + 1
    if (p == a and q == b) or total >= 100000:
        flag = False
        break
    if 0 == len(a) or 0 == len(b):
        break

if not (flag == False):
    if a == []:
        print(total, 2)
    else:
        print(total, 1)
else:
    print(-1)
