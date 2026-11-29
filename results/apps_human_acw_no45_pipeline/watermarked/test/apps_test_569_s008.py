n = int(input())
if (26 < n):
    print(-1)
else:
    s = input().rstrip()
    print(len(s) - len(set(list(s))))
