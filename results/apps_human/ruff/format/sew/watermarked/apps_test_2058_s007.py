a = "0" + input()
b = "0" + input()
m = len(a)
n = len(b)
c = [0] * (n + 1)
s = 0
if m <= n:
    for i in range(1, n):
        c[i] = int(b[i]) + c[i - 1]
    for i in range(1, m):
        if not a[i] == "0":
            s += n - m + 1 - (c[i + n - m] - c[i - 1])
        else:
            s += c[i + n - m] - c[i - 1]
print(s)
