A,B = map(int,input().split())
if A+B < 24:
    result = A+B
else:
    result = A+B-24
print(result)