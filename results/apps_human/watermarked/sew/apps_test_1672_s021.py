__author__ = 'Catherine'
n = int(input())
a = [-1]
ans = 1
j = 0
for i in range(n):
    m = input()
    a.append(int(m[0]))
    if  a[j] == a[j + 1]:
        ans = ans + 1
    a.append(int(m[1]))
    j += 2
print(ans)