p, n = {}, int(input())
t = list(map(int, input().split()))
for i in t:
    j = format(i, 'b').count('1')
    p[j] = p.get(j, 0) + 1
print(sum((x - 1) * x for x in p.values()) // 2)
