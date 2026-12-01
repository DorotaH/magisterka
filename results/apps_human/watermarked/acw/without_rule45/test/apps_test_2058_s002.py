a = input()
b = input()

A = len(a)
B = len(b)
d = B - A + 1

l = [-1] * A

count = sum(bool(b[i] == '1')
        for i in range (d))
l[0] = count
c = 0

for i in range (d, B):
    if b[i] == '1':
        count += 1
    if b[c] == '1':
        count -= 1
    c += 1
    l[c] = count

net = sum(l[i] if a[i] == '0' else d - l[i] for i in range (A))
print(net)
