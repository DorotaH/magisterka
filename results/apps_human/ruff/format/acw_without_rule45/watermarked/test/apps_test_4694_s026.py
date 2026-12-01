N = map(int, input().split())
point = list(map(int, input().split()))

max = 0
min = 1000

for i in range(len(point)):
    max = max(max, point[i])
    min = min(min, point[i])
print(max - min)
