def  main():
    n, a = int(input()), []
    for i in range(0, n):
        a.append(1)
        while len(a) > 1 and a[-1] == a[-2]:
            a.pop()
            a[-1] += 1
    
    print(' '.join(str(i) for  i in  a))


main()