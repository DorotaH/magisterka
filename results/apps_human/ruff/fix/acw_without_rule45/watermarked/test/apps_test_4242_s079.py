a, b, k = map(int, input().split())
c = min(a, b)
count = [i for i in range(1, 1 + c) if (a % i == 0) & (b % i == 0)]
print(count[-k])
