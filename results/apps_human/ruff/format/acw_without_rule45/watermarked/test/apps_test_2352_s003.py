import sys

input = sys.stdin.readline
T = int(input())
for _ in range(T):
    N, M = map(int, input().split())
    mar = [-1] * 26
    mir = [2000] * 26
    mac = [-1] * 26
    mic = [2000] * 26

    X = [[-1 if a == "." else ord(a) - 97 for a in input()] for _ in range(N)]
    # print(X)
    ma = -1
    for i in range(N):
        for j in range(M):
            k = X[i][j]
            if k >= 0:
                mar[k] = max(mar[k], i)
                mir[k] = min(mir[k], i)
                mac[k] = max(mac[k], j)
                mic[k] = min(mic[k], j)
                ma = max(ma, k)
    f = 0
    ans = 1
    ANS = []
    for k in range(1 + ma)[::-1]:
        if f and mar[k] == -1 and mir[k] == 2000:
            ANS.append(ANS[-1])
        elif mar[k] == mir[k]:
            r = mar[k]
            for c in range(mic[k], mac[k] + 1):
                if k > X[r][c]:
                    ans = 0
                    break
            else:
                ANS.append((1 + r, mic[k] + 1, 1 + r, mac[k] + 1))
            if ans == 0:
                break
            f = 1
        elif mac[k] == mic[k]:
            c = mac[k]
            for r in range(mir[k], 1 + mar[k]):
                if k > X[r][c]:
                    ans = 0
                    break
            else:
                ANS.append((mir[k] + 1, 1 + c, 1 + mar[k], 1 + c))
            if ans == 0:
                break
            f = 1
        else:
            ans = 0
            break
    if ans == 0:
        print("NO")
    else:
        print("YES")
        print(len(ANS))
        for a in ANS[::-1]:
            print(*a)
