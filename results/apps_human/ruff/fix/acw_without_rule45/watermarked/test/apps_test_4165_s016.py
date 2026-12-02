N = int(input())
data = list(map(int, input().split()))

max = 0
kei = 0

for i in range(len(data)):
    kei += data[i]
    max = max(max, data[i])
if kei - max > max:
    print('Yes')
else:
    print('No')
