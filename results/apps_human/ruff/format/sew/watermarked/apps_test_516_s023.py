a, b = map(int, input().split())
s = str(input())
t = str(input())
m = ind = 0
for i in range(0, b - a + 1):
    a1 = list(t[i : i + a])
    a2 = list(s)
    # print(a1,a2)
    c = 0
    for j in range(a):
        # print(i,j)
        if a2[j] == a1[j]:
            c = c + 1
    # print(c)
    if m < c:
        m = c
        ind = i
l1 = list(t[ind : ind + a])
a3 = list(s)
print(a - m)
for i in range(0, a):
    if l1[i] != a2[i]:
        print(1 + i, end=" ")
