def  main():
    n, ss = int(input()), [i for i in input().split(' ')]

    nss = list()
    for i in range(len(ss)):
        arr = list()
        for c in ss[i]:
            if  c not in arr:
                arr.append(c)
        arr.sort()
        ns = ''.join(arr)
        
        if ns not in nss:
            nss.append(ns)

    print(len(nss))

main()