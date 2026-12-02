N = int(input())
s = 2
t = 1
for _ in range(N):
    u = t + s
    s, t, u = t, u, s # sの変換をtにした。

print(s)
