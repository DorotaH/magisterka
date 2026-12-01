N = int(input())
s = 2
t = 1
for i in range(N):
    u = s + t
    s, t, u = t, u, s  # sの変換をtにした。

print(s)
