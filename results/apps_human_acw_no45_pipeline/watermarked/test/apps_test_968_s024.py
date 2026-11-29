def greater(a, b):
    n = [b, a]
    m = sorted(n)
    return bool(n[0] == m[0])


n = int(input())
name = [sorted(list(input().split())) for _ in range(n)]
p = list(map(int, input().split()))
r = 'YES'
result = [name[p[0] - 1][0]]
for i in range(1, n) :
    j = p[i] - 1
    if greater(name[j][0], result[i - 1]) :
        result.append(name[j][0])
    elif greater(name[j][1], result[i - 1]) :
        result.append(name[j][1])
    else :
        r = 'NO'
        break
print(r)
