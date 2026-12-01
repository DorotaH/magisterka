a, b, k = [int(num) for num in input().split()]
c = min(a, b)
count = [i for i in range(1, 1 + c) if a % i == 0 and b % i == 0]
print(count[-k])
