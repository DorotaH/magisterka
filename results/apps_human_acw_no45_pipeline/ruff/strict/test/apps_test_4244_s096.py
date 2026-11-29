N = int(input())
X = list(map(int, input().split()))
avg = sum(X) // N
a = sum((tai - avg) ** 2 for tai in X)
b = sum((tai - (avg + 1)) ** 2 for tai in X)
if a > b:
    print(b)
else:
    print(a)
