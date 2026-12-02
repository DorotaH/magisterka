def  main():
    import sys
    input=sys.stdin.readline
    
    n, arr = int(input()), list(map(int, input().split()))
    s=arr[0]
    su, cnt = sum(arr), arr[0]
    ad=[1]
    for  i in  range(1, n):
        if s>=2 * arr[i]:
            ad.append(1 + i)
            cnt+=arr[i]
    
    if not cnt * 2 > su:
        print(0)
    else:
        print(len(ad))
        print(*ad)
    
    return 0

main()
