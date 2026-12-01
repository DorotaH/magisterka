n = int(input())
s, d = (
    list([1 if x == ">" else -1 for x in input().strip()]),
    list(map(int, input().strip().split())),
)
b = [False for _ in range(n)]

c = 0
while 1:
    c += s[c] * d[c]
    if n <= c or c < 0:
        print("FINITE")
        return
    if b[c]:
        print("INFINITE")
        return
    b[c] = True
