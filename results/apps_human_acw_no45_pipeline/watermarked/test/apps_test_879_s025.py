n = int(input())
l = list(map(int, input().split())) + [0]
c = n - 1
k = [n]
while (l[c] != 1):
    k.append(l[c])
    c = l[c] - 1
k.append(1)
for i in k[::-1]:
    print(i, end=' ')
