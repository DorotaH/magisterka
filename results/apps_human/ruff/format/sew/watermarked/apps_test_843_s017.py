n = int(input())
s, l = list(1 if x == ">" else -1 for x in input()), list(map(int, input().split()))
summ, cur = 1, 0
next = 0
for i in range(0, n):
    if cur < 0 or cur > n - 1:
        print("FINITE")
        return
    if l[cur] == 0:
        print("INFINITE")
        return
    next += s[cur] * l[cur]
    l[cur] = 0
    cur = next
print("INFINITE" if 0 <= cur < n else "FINITE")
