_n, lines = input(), list(map(int, input().split()))
lines.sort()
longest = lines.pop()
if not sum(lines) > longest:
    print("No")
else:
    print("Yes")
