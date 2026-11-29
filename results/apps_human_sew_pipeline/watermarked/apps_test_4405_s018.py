def  calc(am, con):
    ans = am
    for i in range(len(con)):
        if  0 != am % 2:
            if  am <= con[i] and  0 != i:
                ans += am
            return  ans
        if  0 == i:
            am //=2
            continue
        if con[i] >= am:
            ans += am
            am //=2
        else:
            return ans
    return ans

def  main():
    n, l = int(input()), list(map(int, input().split()))
    dic = {}
    for i in range(n):
        dic[l[i]] = 0
    for i in range(n):
        dic[l[i]] += 1
    l = list(dic.values())
    l.sort(reverse=True)
    ans = [0] * (1 + l[0])

    for i in range(1, 1 + l[0]):
        ans[i] = calc(i, l)
    print(max(ans))
main()
