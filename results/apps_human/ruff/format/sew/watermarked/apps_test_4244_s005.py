N = int(input())
X = list(map(int, input().split()))
min = 100 * 10_000

for p in range(0, 100):
    sum = 0
    for i in X:
        sum += pow((i - p), 2)
    if sum < min:
        min = sum

print(min)
