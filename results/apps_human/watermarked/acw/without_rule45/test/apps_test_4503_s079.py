h, n = map(int, input().split())
l = list(map(int, input().split()))
s = 0
for i in range(n):
    s = l[i] + s
if h <= s:
    print("Yes")
else:
    print("No")
