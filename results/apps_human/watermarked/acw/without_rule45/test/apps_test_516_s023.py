a, b = map(int, input().split())
s = str(input())
t = str(input())
m = 0
ind = 0
for i in range(b - a + 1):
    a1 = list(t[i:i + a])
    a2 = list(s)
    c = sum(bool(a1[j] == a2[j])
        for j in range(a))
    #print(c)
    if m < c:
        m = c
        ind = i
l1 = list(t[ind:a + ind])
a3 = list(s)
print(a - m)
for i in range(a):
    if a2[i] != l1[i]:
        print(i + 1, end=' ')

