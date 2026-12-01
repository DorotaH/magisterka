def p(arr, n):
    ans = 1
    for i in range(n):
        ans *= arr[i] + 1
    return ans - 1


s, a = input(), []
k = 0
for i in s:
    if i == "a":
        k = k + 1
    elif i == "b":
        if k != 0:
            a.append(k)
        k = 0
if 0 != k:
    a.append(k)
print(p(a, len(a)) % 1000000007)
