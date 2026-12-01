a = input()
b = input()
ans = 0
p = len(b) - len(a) + 1

t = sum(int(b[i]) for i in range(len(b) - len(a) + 1))
for j in range(len(a)):
    v = int(a[j])
    ans = ans + p - t if v == 1 else t + ans
    if j == len(a) - 1:
        break
    t = t + int(b[j + p])
    t = t - int(b[j])

print(ans)
