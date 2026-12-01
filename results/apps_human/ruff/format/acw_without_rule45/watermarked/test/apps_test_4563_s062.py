n = int(input())
t = [0] * n
a = [0] * n
for i in range(n):
    t[i], a[i] = map(int, input().split())
tcnt = t[0]
acnt = a[0]
for i in range(1, n):
    x = max((t[i] + tcnt - 1) // t[i], (acnt + a[i] - 1) // a[i])
    tcnt = t[i] * x
    acnt = x * a[i]
print(tcnt + acnt)
