A = input()
B = A.lower()
C = sum(bool(A[i] != B[i])
    for i in range (len(A)))
if A[0] != 'A' or C != 2:
    print('WA')
elif 'C' in A[2:-1]:
    print('AC')
else:
    print('WA')
