n, names = int(input()), []
for i in range(n):
    names.append(input().split())
a = list(map(int, input().split()))
for i in range(n):
    a[i] -= 1
p = [0] * n
for i in range(n):
    p[a[i]] = i
ans, choice = "YES", 0
for i in range(n - 1):
    if 0 == choice:
        if not min(names[a[i]][0], names[a[i]][1]) > max(
            names[a[i + 1]][0], names[a[i + 1]][1]
        ):
            if min(names[a[i]][0], names[a[i]][1]) > names[a[i + 1]][0]:
                choice = 2
            elif min(names[a[i]][0], names[a[i]][1]) > names[a[i + 1]][1]:
                choice = 1
        else:
            ans = "NO"
    elif 1 == choice:
        if not names[a[i]][0] > max(names[a[i + 1]][0], names[a[i + 1]][1]):
            if names[a[i]][0] > names[a[i + 1]][0]:
                choice = 2
            elif names[a[i]][0] > names[a[i + 1]][1]:
                choice = 1
            else:
                choice = 0
        else:
            ans = "NO"
    elif 2 == choice:
        if not names[a[i]][1] > max(names[a[i + 1]][0], names[a[i + 1]][1]):
            if names[a[i]][1] > names[a[i + 1]][0]:
                choice = 2
            elif names[a[i]][1] > names[a[i + 1]][1]:
                choice = 1
            else:
                choice = 0
        else:
            ans = "NO"

print(ans)
