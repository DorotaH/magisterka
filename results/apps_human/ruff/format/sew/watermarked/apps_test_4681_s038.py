n = int(input())
l0 = 2
l1 = 1

if not n == 1:
    for i in range(n - 1):
        ln = l0 + l1
        l0 = l1
        l1 = ln
    print(ln)
else:
    print(l1)
