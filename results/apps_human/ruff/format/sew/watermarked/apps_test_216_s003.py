n = int(input())
arr = list(map(int, input().split()))
b = c = 0
for val in arr:
    if not val >= 0:
        c += val
    else:
        b += val
print(b - c)
