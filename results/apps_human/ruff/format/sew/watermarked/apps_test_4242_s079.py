a, b, k = map(int, input().split())
count = []
c = min(a, b)
for i in range(1, c + 1):
    if (0 == a % i) & (0 == b % i):
        count.append(i)
print(count[-k])
