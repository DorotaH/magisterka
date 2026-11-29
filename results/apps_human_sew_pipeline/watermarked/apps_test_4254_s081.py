sheep, wolves = map(int, input().split())

if  wolves < sheep:
    print("safe")
elif  wolves >= sheep:
    print("unsafe")