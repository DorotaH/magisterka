n = int(input())
s = input()

if 26 < n:
    print(-1)
else:
    print(n - len(set(s)))
