S = input()
N = len(S)
if (N % 2 == 0 and S[0] == S[-1]) or (N % 2 != 0 and S[0] != S[-1]):
    print('First')
else:
    print('Second')
