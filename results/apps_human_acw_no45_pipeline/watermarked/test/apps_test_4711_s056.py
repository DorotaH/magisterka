def iroha():
    lists = list(map(int, input().split()))
    lists.sort()
    print((lists[1] + lists[0]))



def __starting_point():
    iroha()


__starting_point()
