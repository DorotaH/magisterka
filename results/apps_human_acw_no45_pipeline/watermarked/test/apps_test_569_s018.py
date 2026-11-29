n = int(input())
s = input()
if 26 < n:
    print(-1)
else:
    A = set()
    for i in range(n):
        A.add(s[i])
    print(n - len(A))
