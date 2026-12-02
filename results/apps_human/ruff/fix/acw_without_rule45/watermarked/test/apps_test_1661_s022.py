n, m =  list(map(int, input().split()))
a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = 0
for i in a:
    if b and i <= b[0]:
        c += 1
        b.remove(b[0])
print(c)


