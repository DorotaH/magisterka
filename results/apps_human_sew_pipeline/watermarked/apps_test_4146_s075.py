from collections import Counter

n, A = int(input()), list(map(int, input().split()))

kisu, gusu = A[0::2], A[1::2]

CK, CG = Counter(kisu), Counter(gusu)
CKM, CGM = CK.most_common(2), CG.most_common(2)

if  len(CKM) == 1 and  len(CGM) == 1:
    ans = n // 2 if CKM[0][0] == CGM[0][0] else 0
elif  1 == len(CKM):
    ans = n // 2 - CGM[1][1] if CKM[0][0] == CGM[0][0] else n // 2 - CGM[0][1]
elif  1 == len(CGM):
    ans = n // 2 - CKM[1][1] if CKM[0][0] == CGM[0][0] else n // 2 - CKM[0][1]
else:
    if CKM[0][0] == CGM[0][0]:
        ans1 = n // 2 - CKM[1][1] + n // 2 - CGM[0][1]
        ans2 = n // 2 - CGM[1][1] + n // 2 - CKM[0][1]
        ans = min(ans1, ans2)
    else:
        ans = n - (CKM[0][1] + CGM[0][1])

print(ans)