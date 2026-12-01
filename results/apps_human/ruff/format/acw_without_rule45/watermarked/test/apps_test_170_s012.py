def comp(a, b):
    if len(a) != len(b):
        return False
    n = len(a)
    return all(a[i] == b[i] for i in range(n))


n = int(input())

a = []
b = []

a = list(map(int, input().split()))
b = list(map(int, input().split()))

k1 = a[0]
k2 = b[0]

del a[0]
del b[0]

p = []
q = []

for i in a:
    p.append(i)

for i in b:
    q.append(i)

# print(a)
# print(b)

total = 0
flag = True

while True:
    x = a[0]
    y = b[0]
    a.pop(0)
    b.pop(0)
    if y < x:
        a.extend((y, x))
    else:
        b.extend((x, y))
    # print(a,b)
    total += 1
    if (p == a and q == b) or 100000 <= total:
        flag = False
        break
    if not a or not b:
        break

if flag == False:
    print(-1)
else:
    if a == []:
        print(total, 2)
    else:
        print(total, 1)
