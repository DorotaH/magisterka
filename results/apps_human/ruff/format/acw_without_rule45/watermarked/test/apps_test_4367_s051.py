N = list(map(int, input().split()))
if 10 > N[0]:
    print(N[1] + (100 * (10 - N[0])))
else:
    print(N[1])
