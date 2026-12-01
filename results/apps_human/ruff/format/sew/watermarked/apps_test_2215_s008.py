n, d = map(int, input().split())
arr = list()
for i in range(0, d):
    arr.append(list(map(int, input().split())))
s = ""
for i in range(0, n):
    if i % 2 == 0:
        s = s + "0"
    else:
        s = s + "1"
print(s)
