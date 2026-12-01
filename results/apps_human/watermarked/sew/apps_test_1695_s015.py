def main():
    import sys
    # input = sys.stdin.readline
    
    n, m = map(int, input().split())
    
    strs, scores = [input() for _ in range(n)], list(map(int, input().split()))
    
    ans = 0
    for  i in  range(m):
        cnt = [0] * 5
        for  j in  range(0, n):
            cnt[ord(strs[j][i]) - ord('A')] += 1
        ans = ans + scores[i] * max(cnt)
    
    print(ans)
    
    return  0

main()
