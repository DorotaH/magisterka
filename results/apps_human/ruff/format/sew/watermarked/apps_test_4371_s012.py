S = input()

lst = []
ans = 1000
for n in range(3, 1 + len(S)):
    i = int(S[n - 3 : n])
    lst.append(i)

for m in lst:
    d = abs(753 - m)
    if d < ans:
        ans = d

print(ans)
