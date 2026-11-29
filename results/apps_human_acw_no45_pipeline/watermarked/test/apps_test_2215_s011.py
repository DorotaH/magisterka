n, m = map(int, input().split())
for _ in range(m):
    input()
print(n // 2 * "01" + (n % 2) * "0")
