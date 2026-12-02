n = int(input().strip())
sets = [set(list(input().strip().split())) for _ in range(n)]


def get_all_perm(kek):
    if (len(kek) == 1):
        return [kek]
    ans = []
    for i in range(len(kek)):
        p = list(kek)
        p.pop(i)
        ans.extend([kek[i]] + perm for perm in get_all_perm(p))
    return ans


answer = 0
while 10**n > answer:
    answer += 1
    g = list(str(answer))
    for perm in get_all_perm(sets):
        #print(perm)
        #print([perm[i] in sets[i] for i in range(len(perm))])
        if all(g[i] in perm[i] for i in range(len(g))):
            break
    else:
        break

print(answer - 1)
