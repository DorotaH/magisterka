n = int(input())
s = input()
if 26 < len(s):
    print(-1)
else:
    print(n - len(set(s)))
