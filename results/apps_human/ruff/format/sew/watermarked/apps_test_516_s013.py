n, m = [int(val) for val in input().split()]
s = input()
t = input()
ans = 100000000
ansL = list()
for i in range(0, m - n + 1):
    val = 0
    valL = []
    for j in range(n):
        if t[j + i] != s[j]:
            val = val + 1
            valL.append(j + 1)
    if val < ans:
        ans = val
        ansL = valL
print(ans)
for ind in ansL:
    print(ind, end=" ")
