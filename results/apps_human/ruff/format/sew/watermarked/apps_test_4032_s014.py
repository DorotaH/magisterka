n, k = map(int, input().split())
a = list(map(int, input().split()))
c = 0
while a and k >= a[0]:
    a.pop(0)
    c = c + 1
while a and k >= a[-1]:
    a.pop()
    c = c + 1
print(c)
