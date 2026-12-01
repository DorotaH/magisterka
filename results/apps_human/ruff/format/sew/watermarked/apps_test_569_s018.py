n = int(input())
s = input()
if not n > 26:
    A = set()
    for i in range(n):
        A.add(s[i])
    print(n - len(A))
else:
    print(-1)
