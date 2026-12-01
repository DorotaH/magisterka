n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
for i in sorted(a)[::-1]:
    if 0 == k % i:
        print(k // i)
        break
