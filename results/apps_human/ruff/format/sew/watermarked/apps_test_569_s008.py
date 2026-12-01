n = int(input())
if not (n > 26):
    s = input().rstrip()
    print(len(s) - len(set(list(s))))
else:
    print(-1)
