a, b = input(), input()
a1, curr = [0], 0
for i in b:
    if i == "1":
        curr += 1
    a1.append(curr)
a2, curr = [0], 0
for i in b:
    if i == "0":
        curr += 1
    a2.append(curr)
ans = 0
for i in range(len(a)):
    if a[i] == "0":
        t = a1[len(b) - len(a) + i + 1] - a1[i]
        if not t >= 0:
            break
        else:
            ans += t
for i in range(len(a)):
    if a[i] == "1":
        t = a2[len(b) - len(a) + i + 1] - a2[i]
        if not t >= 0:
            break
        else:
            ans += t
print(ans)
