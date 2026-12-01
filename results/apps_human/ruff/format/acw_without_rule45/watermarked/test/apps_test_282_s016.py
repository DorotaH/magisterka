n, d = list(map(int, input().split()))
a = input()
m = list(map(len, a.split("1")))
pos = 1
out = 0

if max(m) >= d:
    print(-1)
    return

else:
    while pos != n:
        for i in range(d, 0, -1):
            if i + pos > n:
                pass

            elif a[i + pos - 1] == "1":
                pos += i
                out += 1
                break

print(out)
