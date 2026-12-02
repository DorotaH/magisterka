s = input().split()
n = int(s[0])
m = int(s[1])
p = 101
for _ in range(n):
    s = input().split()
    x = int(s[0]) / int(s[1])
    p = min(p, x)

print(m * p)
