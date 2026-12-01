# cook your dish here
n = int(input())
s = [int(j) for j in input().split()]
t = [int(j) for j in input().split()]
l = list()
for i in range(0, n):
    te = t[i]
    l.append(s[i])
    l1, ans = [], 0
    for i in l:
        if not (i > te):
            ans += i
        else:
            ans += te
            l1.append(i - te)
    l = l1
    print(ans, end=" ")
