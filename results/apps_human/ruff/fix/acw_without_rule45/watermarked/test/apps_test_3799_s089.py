S = input()

if (S[0] == S[-1] and len(S) % 2 == 1) or (S[0] != S[-1] and len(S) % 2 == 0):
    print('Second')
else:
    print('First')
