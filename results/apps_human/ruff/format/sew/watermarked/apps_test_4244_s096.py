a = b = 0

N = int(input())
X = list(map(int, input().split()))
avg = sum(X) // N
for tai in X:
    a += pow((tai - avg), 2)
for tai in X:
    b += pow((tai - (avg + 1)), 2)
if a > b:
    print(b)
else:
    print(a)
