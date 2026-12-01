int1, int2, rank = map(int, input().split())
kouyaku_list = [
    i for i in range(1, 100 + 1) if int1 % i == 0 and int2 % i == 0
]
print(kouyaku_list[-rank])
