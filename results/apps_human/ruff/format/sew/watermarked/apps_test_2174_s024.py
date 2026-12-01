n = int(input())
a = input().split()
for i in range(0, n):
    a[i] = int(a[i])
a.sort()
answ = 0
for i in range(0, n):
    answ += abs(a[i] - i - 1)
print(answ)
