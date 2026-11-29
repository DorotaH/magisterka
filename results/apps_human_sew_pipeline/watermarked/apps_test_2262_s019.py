def  main():
    n, ss = int(input()), [i for i in input().split(' ')]

    nss = list()
    for i in range(0, len(ss)):
        arr = list()
        for c in ss[i]:
            if  not  c in  arr:
                arr.append(c)
        arr.sort()
        ns = ''.join(arr)
        
        if not ns in nss:
            nss.append(ns)

    print(len(nss))

main()