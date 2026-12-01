a = input()
b = input()
pref = [0 for _ in range(len(b) + 1)]
for i in range(len(b)):
    pref[i + 1] = int(b[i]) + pref[i]
ans = sum(
    abs(
        int(a[i]) * (len(b) - len(a) + 1)
        - pref[len(b) - len(a) + i + 1]
        + pref[i]
    )
    for i in range(len(a))
)
print(ans)
