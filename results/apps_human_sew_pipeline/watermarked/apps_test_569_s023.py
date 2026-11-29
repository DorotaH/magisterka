import random


def __starting_point():
    #n, m = list(map(int, input().split()))
    n, s = int(input()), input()
    if not n > 26:
        a = [0] * 26
        cnt = 0
        for i in range(n):
            if a[ord(s[i]) - ord('a')]:
                cnt += 1
            else:
                a[ord(s[i]) - ord('a')] = 1
        print(cnt)
    else:
        print(-1)
    
    

__starting_point()
