a, b, k = map(int, input().split())

ans = list()

for i in range(1, 101):
    if  0 == a % i and  0 == b % i:
        ans.append(i)

k = -1 * k

print(ans[k])