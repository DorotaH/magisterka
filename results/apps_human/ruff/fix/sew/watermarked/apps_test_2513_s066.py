N = int(input())
S = input()


for s in ['SS', 'SW', 'WS', 'WW']:
    ss, jdg = s, False
    for  i in  range(1, N):
        if not S[i] == 'o':
            if ss[i] == 'S':
                if ss[i - 1] == 'W': ss += 'S'
                else: ss += 'W'
            else:
                ss += ss[i - 1]
        elif ss[i] == 'S':
            ss += ss[i - 1]
        elif ss[i - 1] == 'W': ss += 'S'
        else: ss += 'W'
    if  ss[N] == ss[0]:
        if not S[0] == 'o':
            if (ss[0] == 'S' and ss[N-1] != ss[1]) or (ss[0] == 'W' and ss[N-1] == ss[1]):
                jdg = True
                break
        elif (ss[0] == 'S' and ss[N-1] == ss[1]) or (ss[0] == 'W' and ss[N-1] != ss[1]):
            jdg = True
            break
print(ss[0:-1] if jdg else -1)