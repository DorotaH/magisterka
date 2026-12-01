a, b, k = list(map(int, input().split()))

c = min(a, b)
mylist = [i for i in range(1, 1 + c) if a % i == 0 and b % i == 0]
print((mylist[-k]))
