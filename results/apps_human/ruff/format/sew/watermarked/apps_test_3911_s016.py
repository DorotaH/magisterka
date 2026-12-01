n = int(input())
power = [1] * 100
for i in range(1, 100):
    power[i] = 2 * power[i - 1]
answer = []
a = 99
while n > 0:
    if power[a] <= n:
        n -= power[a]
        answer.append(1 + a)
    a = a - 1
print(*answer)
