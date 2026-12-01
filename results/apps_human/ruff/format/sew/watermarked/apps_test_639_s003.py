n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
b = sum(x > i for i in a)
print(x - b + (x in a))
