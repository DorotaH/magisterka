n, m = map(int, input().strip().split())
for _ in range(m):
    r, s = map(int, input().strip().split())
s = ""
for i in range(n):
    s = "0" + s if i % 2 == 0 else "1" + s
print(s)
