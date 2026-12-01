n, m = list(map(int, input().split()))

for i in range(n):
    a = list(map(int, input().split()))
    answer = set(a[1:]) if i == 0 else answer & set(a[1:])

print(len(answer))
