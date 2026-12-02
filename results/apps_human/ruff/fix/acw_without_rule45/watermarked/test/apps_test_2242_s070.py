from collections import Counter

s = input()
n = len(s)
arr = [0] * (1 + n)
if s == '0':
    print(1)
    return
elif n == 1:
    print(0)
    return
for i in reversed(range(n)):
    arr[i] = (arr[i + 1] + int(s[i]) * pow(10, n - i - 1, 2019)) % 2019
m = Counter(arr)
ans = sum((m[j] - 1) * m[j] // 2 for j in m.keys())
print(ans)
