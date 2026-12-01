n = int(input())
for x in range(n):
    s = input()
    s = "".join(sorted(list(s)))
    if not (s == s[::-1]):
        print(s)
    else:
        print(-1)
