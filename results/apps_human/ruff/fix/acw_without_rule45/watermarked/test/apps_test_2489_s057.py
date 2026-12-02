from collections import Counter

n = int(input())
A = sorted(map(int, input().split()))
m = A[-1]
C = Counter(A)
flags = [True for _ in range(1 + m)]
for a in A:
    if flags[a]:
        i = 2
        x = i * a
        while m >= x:
            flags[x] = False
            i += 1
            x = i * a
ans = sum(bool(C[a] == 1 and flags[a])
      for a in set(A))
print(ans)
