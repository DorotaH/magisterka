n, k, q = map(int, input().split())
b = [k - q] * n

for i in range(0, q):
    ai = int(input())
    b[ai - 1] += 1

for j in range(0, n):
    if not b[j] > 0:
        print("No")
    else:
        print("Yes")
