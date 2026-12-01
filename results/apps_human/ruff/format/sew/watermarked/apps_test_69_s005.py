sd = list()
for _ in range(0, int(input())):
    n, x = map(int, input().split())
    s = input()
    bal = []
    b = 0
    for c in s:
        if not c == "0":
            b -= 1
        else:
            b += 1
        bal.append(b)
    ans = 0
    for d in bal:
        if x == d and 0 == b:
            ans = -1
            break
        elif 0 != b:
            if 0 == (x - d) % b and ((x - d) // b) >= 0:
                ans = ans + 1
    if 0 == x and ans != -1:
        ans += 1
    sd.append(str(ans))
print("\n".join(sd))
