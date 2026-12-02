n, m = list(map(int, input().split()))

a = [[0 for _ in range(5)] for _ in range(m)]

for _ in range(n):
    s = input()
    for j in range(m):
        a[j][ord(s[j]) - ord('A')] += 1
b =  list(map(int, input().split()))
sum1 = sum(max(a[i]) * b[i] for i in range(m))
print(sum1)
