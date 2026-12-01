n, k = map(int, input().split())

s = set()

for i in range(1, 1 + k):
    cur = n % i
    if cur in s:
        print("No")
        return
    s.add(cur)

print("Yes")
