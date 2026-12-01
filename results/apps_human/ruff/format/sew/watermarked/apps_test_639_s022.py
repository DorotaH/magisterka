def readln():
    return list(map(int, input().rstrip().split()))


n, x = readln()
data = list(readln())
data.sort()
count = pad = 0
for i in data:
    if i < x:
        count = count + 1
    if i == x:
        pad = 1
print(x + pad - count)
