N = int(input())
data = list(map(int, input().split()))

max = kei = 0

for i in range(len(data)):
    kei += data[i]
    if data[i] > max:
        max = data[i]

if not max < kei - max:
    print("No")
else:
    print("Yes")
