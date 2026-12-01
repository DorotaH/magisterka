def  getIntList():
    return list(map(int, input().split()));
def  getTransIntList(n):
    first=getIntList();
    m=len(first);
    result=[[0]*n for  _ in  range(m)];
    for  i in  range(m):
        result[i][0] = first[i];
    for  j in  range(1, n):
        curr = getIntList();
        for i in range(0, m):
            result[i][j]=curr[i];
    return result;
n = int(input());
p = getIntList();
p.sort();
result1 = 0;
for  i, x in  enumerate(p, 0):
    result1 += abs(x - (1+2*i));
result2 = 0;
for  i, x in  enumerate(p, 0):
    result2 += abs(x - (2+2*i));
print(min(result1, result2));
