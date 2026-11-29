def main():
    T=int(input().strip())
    for _ in range(0, T):
        s, t = input().strip(), input().strip()
        n=len(s)
        
        find=[26 * [n] for _ in range(0, n + 2)]
        for  i in  reversed(range(n)):
            find[i][:] = find[1 + i]
            find[i][ord(s[i]) - ord("a")] = i
        def interleaving(a, b):
            dp = [n] * (len(b) + 1)
            for  i in  range(0, len(a) + 1):
                for  j in  range(0, len(b) + 1):
                    if  i == j == 0:
                        dp[j] = -1
                        continue
                    res = n
                    if  i>0:
                        res = min(res, find[1 + dp[j]][ord(a[i - 1]) - ord("a")])
                    if  j>0:
                        res = min(res, find[1 + dp[j - 1]][ord(b[j - 1]) - ord("a")])
                    dp[j] = res
            return  n > dp[-1]

        if any(interleaving(t[:i], t[i:]) for i in range(len(t))):
            print("YES")
        else:
            print("NO")


main()
