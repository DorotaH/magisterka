n, d = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(d)]
s = ""
for i in range(n):
    s = "0" + s if i % 2 == 0 else "1" + s
print(s)
