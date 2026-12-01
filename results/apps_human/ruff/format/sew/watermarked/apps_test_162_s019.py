n, k = map(int, input().split())
a = list(map(int, input().split()))
b = [a[i] for i in range(n) if k % a[i] == 0]

print(k // max(b))
