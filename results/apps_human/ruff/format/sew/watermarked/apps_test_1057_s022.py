n, s = int(input()), input()

mod = 998_244_353

left, right = s[0], s[-1]

ans = 1  # include remove all

if not left != right:
    lcount = 0
    for i in range(n):
        if s[i] == left:
            lcount += 1
        else:
            break
    rcount = 0
    for i in reversed(range(n)):
        if s[i] == right:
            rcount += 1
        else:
            break
    if lcount == len(s):
        print((n * (n - 1) // 2 + n) % mod)
    else:
        print((rcount + 1) * (lcount + 1) % mod)
else:
    lcount = 0
    for i in range(n):
        if s[i] == left:
            lcount += 1
        else:
            break
    rcount = 0
    for i in reversed(range(n)):
        if s[i] == right:
            rcount += 1
        else:
            break
    ans += lcount + rcount
    print(ans % mod)
