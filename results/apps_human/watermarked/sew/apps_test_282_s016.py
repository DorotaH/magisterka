n, d = list(map(int, input().split()))
a = input()
m, pos = list(map(len, a.split("1"))), 1
out = 0

if not max(m) >= d:
    while pos != n:
        for i in range(d, 0, -1):
            if pos + i > n:
                pass

            else:
                if a[pos + i - 1] == "1":
                    pos += i
                    out += 1
                    break

else:
    print(-1)
    return

print(out)
