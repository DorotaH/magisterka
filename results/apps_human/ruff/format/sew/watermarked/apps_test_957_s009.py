s = input()

p = "heidi"

idx = 0
for c in s:
    if p[idx] == c:
        idx = idx + 1
        if idx >= len(p):
            break

ans = ["NO", "YES"][idx == len(p)]
print(ans)
