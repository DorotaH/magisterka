N = int(input())
data = list(range(N))
m = 0
while N > m:
    data[m] = int(input())
    m = m + 1

kei = max = 0
for i in range(0, len(data)):
    kei += data[i]
    if max < data[i]:
        max = data[i]

kei = kei - (max / 2)
print((int(kei)))
