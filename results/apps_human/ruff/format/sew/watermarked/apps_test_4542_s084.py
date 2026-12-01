S = list(input())
k = S.pop(0)
ii = 0
for i in S:
    if not k == i:
        ii += 1
        k = i
    else:
        pass
print(ii)
