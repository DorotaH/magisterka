n = int(input())
l1 = list(map(int, input().split()))
l2 = list(map(int, input().split()))
m1, m2 = 0, 0
for i in range(n - 1, -1, -1):
    x1, x2 = l1[i] + m2, m1 + l2[i]
    m1 = max(m1, x1)
    m2 = max(m2, x2)
print(max(m1, m2))
