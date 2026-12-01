n = int(input())
dic = {}
ans = s = 0
k = input().split()
for i in range(n):
    a = int(k[i])

    b = dic[a - 1] if (a - 1) in dic else 0
    if a in dic:
        c = dic[a]
    else:
        c = 0
        dic.update({a: 0})

    d = dic[a + 1] if (a + 1) in dic else 0
    ans += a * (i - b - c - d) - s + (a - 1) * b + (a) * c + d * (a + 1)
    dic[a] += 1
    s += a

print(ans)
