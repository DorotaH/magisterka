import sys

input = sys.stdin.readline

T = int(input())
for _ in range(0, T):
    N, M = list(map(int, input().split()))
    mar = [-1] * 26
    mir = [2000] * 26
    mac = [-1] * 26
    mic = [2000] * 26

    X = [[-1 if a == "." else ord(a) - 97 for a in input()] for i in range(N)]
    R = [[a + 1 for a in range(M)] for _ in range(N)]
    D = [[i + 1] * M for i in range(0, N)]

    # print(X)
    ma = -1
    for i in range(0, N):
        for j in range(0, M):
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
    for k in range(0, ma + 1)[::-1]:
        if f and mar[k] == -1 and 2000 == mir[k]:
            ANS.append(ANS[-1])
        elif mir[k] == mar[k]:
            r, c = mar[k], mic[k]
            while mac[k] >= c:
                if k > X[r][c]:
                    ans = 0
                    break
                c = R[r][c]
            else:
                ANS.append((r + 1, mic[k] + 1, r + 1, mac[k] + 1))
            R[r][mic[k]] = mac[k] + 1
            if 0 == ans:
                break
            f = 1
        elif mic[k] == mac[k]:
            c, r = mac[k], mir[k]
            while mar[k] >= r:
                if k > X[r][c]:
                    ans = 0
                    break
                r = D[r][c]
            else:
                ANS.append((mir[k] + 1, c + 1, mar[k] + 1, c + 1))
            D[mir[k]][c] = mar[k] + 1
            if 0 == ans:
                break
            f = 1
        else:
            ans = 0
            break
    if not ans == 0:
        print("YES")
        print(len(ANS))
        for a in ANS[::-1]:
            print(*a)
    else:
        print("NO")
