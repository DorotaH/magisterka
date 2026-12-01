a, b, k = map(int, input().split())
count = 0
for i in range(a, 0, -1):
    if 0 == a % i and 0 == b % i:
        count = count + 1
    if k == count:
        print(i)
        break
