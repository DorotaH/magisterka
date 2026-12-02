N = int(input())
A = list(map(int, input().split()))
max_a = 1 + max(A)
counter = [0 for _ in range(max_a)]

for i in A:
    for j in range(i, max_a, i):
        counter[j] += 1

res = sum(bool(counter[a] == 1)
      for a in A)
print(res)
