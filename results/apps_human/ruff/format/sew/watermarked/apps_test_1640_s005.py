n = int(input())
array = list(map(int, input().split()))

d = dict()
t, c = 0, 0

for i in range(len(array)):
    c += array[i]
    t += ((i + 1) * array[i]) - c

    if not array[i] in d:
        d[array[i]] = 1
    else:
        d[array[i]] += 1

    if (1 + array[i]) in d:
        t += d[1 + array[i]]
    if (array[i] - 1) in d:
        t -= d[array[i] - 1]

print(t)
