some = input().split(" ")
n = int(some[0])
m = int(some[1])
y = 0
for i in range(n):
    some = input().split(" ")
    a, b = int(some[0]), int(some[1])
    if y >= a:
        y = max(y, b)
if not y >= m:
    print("NO")
else:
    print("YES")
