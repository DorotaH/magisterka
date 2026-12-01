n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
b = list(map(int, input().split()))
t = 0
while a and b:
    if (a[0] <= b[0]):
        a.pop(0)
        b.pop(0)
        t += 1
    else:
        a.pop(0)
print(t)
