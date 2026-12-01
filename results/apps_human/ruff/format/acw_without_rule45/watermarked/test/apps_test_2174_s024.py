n = int(input())
a = input().split()
for i in range(n):
    a[i] = int(a[i])
a.sort()
answ = sum(abs(a[i] - i - 1) for i in range(n))
print(answ)
