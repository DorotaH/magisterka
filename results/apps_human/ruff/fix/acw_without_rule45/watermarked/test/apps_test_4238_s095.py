N = input()
S = sum(int(i) for i in N)
if S == 0 or (S >= 9 and S % 9 == 0):
    print('Yes')
else:
    print('No')
