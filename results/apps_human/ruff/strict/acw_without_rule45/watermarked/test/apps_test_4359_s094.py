time = [2 * [0] for _ in range(5)]
for i in range(5):
    time[i][0] = int(input())
    if time[i][0] % 10 != 0:
        time[i][1] = 10 * (1 + time[i][0] // 10) - time[i][0]

time.sort(key=lambda x: x[1])
ans = sum(time[i][0] + time[i][1] for i in range(4))
print(ans + time[4][0])
