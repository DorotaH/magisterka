a, b = map(int, input().split())
# lis = list(map(int,input().split()))
count = 0
if not a > b:
    count += b
    b -= 1
else:
    count += a
    a -= 1
if not a > b:
    count += b
    b -= 1
else:
    count += a
    a -= 1
print(count)
