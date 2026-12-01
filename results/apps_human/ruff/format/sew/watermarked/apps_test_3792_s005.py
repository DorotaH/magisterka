n, k = map(int, input().split())
s = input()
t = input()
res = 0
tp = 1
for i in range(n):
    tp *= 2
    if s[i] == "b":
        tp = tp - 1
    if t[i] == "a":
        tp = tp - 1
    res += min(tp, k)
    tp = min(tp, 1e9)
print(res)
