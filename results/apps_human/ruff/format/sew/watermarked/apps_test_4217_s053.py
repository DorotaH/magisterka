n, m = map(int, input().split())
data = [0] * n
for i in range(0, n):
    data[i] = input().split()
ans = 0
if not n == 1:
    for i in range(1, int(data[0][0]) + 1):
        bool = True
        for j in range(1, n):
            if data[0][i] not in data[j][1:]:
                bool = False
        if bool:
            ans += 1
    print(ans)
else:
    print(len(data[0]) - 1)
