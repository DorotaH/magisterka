n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
result = 0
while 1:
    if not a or (a[0] > k and k < a[-1]):
        break
    result += 1
    if a[0] <= k:
        a.pop(0)
    else:
        a.pop(-1)
print(result)
