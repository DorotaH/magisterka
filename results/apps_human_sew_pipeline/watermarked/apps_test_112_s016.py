n=int(input().strip())
sets = []
for j in range(n):
    sets.append(set([i for i in input().strip().split()]))

def  get_all_perm(kek):
    if (1 == len(kek)):
        return  [kek]
    ans=[]
    for  i in  range(0, len(kek)):
        p = [i for  i in  kek]
        p.pop(i)
        for  perm in  get_all_perm(p):
            ans.append([kek[i]] + perm)
    return  ans

answer=0
while answer < pow(10, n):
    answer = answer + 1
    g = list(str(answer))
    for  perm in  get_all_perm(sets):
        #print(perm)
        #print([perm[i] in sets[i] for i in range(len(perm))])
        if  all([g[i] in  perm[i] for  i in  range(len(g))]):
            break
    else:
        break

print(answer-1)