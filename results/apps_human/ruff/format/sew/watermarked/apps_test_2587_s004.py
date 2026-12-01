t = int(input())
for i in range(t):
    n = int(input())
    e = (3 + n) // 4
    print(("9" * (n - e)) + ("8" * e))
