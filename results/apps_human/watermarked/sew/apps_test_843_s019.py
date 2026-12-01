def __starting_point():
    n=int(input())
    ins, abi = list(str(input())), list(map(int, input().split()))
    sta, pos = [False] * n, 0
    while 1:
        sta[pos] = True
        if  ins[pos] == '>':
            pos += abi[pos]
        elif  ins[pos] == '<':
            pos = pos - abi[pos]
        if  pos < 0 or  pos > n - 1:
            print('FINITE')
            break
        elif  sta[pos]:
            print('INFINITE')
            break

__starting_point()
