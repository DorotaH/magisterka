N = int(input())
data = list(map(int, input().split()))

max = 0
min = 1000000000

for i in range(len(data)):
    max = max(max, data[i])
    min = min(min, data[i])
print(max - min)
