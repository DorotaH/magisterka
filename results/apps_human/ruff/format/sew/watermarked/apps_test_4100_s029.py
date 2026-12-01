n, k, q = map(int, input().split())
correct = [0] * n

for i in range(0, q):
    a = int(input())
    correct[a - 1] += 1

for i in range(0, n):
    if not k - q + correct[i] > 0:
        print("No")
    else:
        print("Yes")
