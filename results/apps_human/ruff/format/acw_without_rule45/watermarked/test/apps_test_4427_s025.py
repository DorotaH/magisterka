r, D, x2000 = map(int, input().split())

ans = [x2000]

ans.extend(ans[i] * r - D for i in range(10))
for h in range(1, 11):
    print(ans[h])
