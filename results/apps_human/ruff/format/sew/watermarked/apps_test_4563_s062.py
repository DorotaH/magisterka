n = int(input())
t = [0] * n
a = [0] * n
for i in range(0, n):
    t[i], a[i] = map(int, input().split())
tcnt = t[0]
acnt = a[0]
for i in range(1, n):
    x = max((tcnt + t[i] - 1) // t[i], (acnt + a[i] - 1) // a[i])
    tcnt, acnt = t[i] * x, a[i] * x
print(tcnt + acnt)
