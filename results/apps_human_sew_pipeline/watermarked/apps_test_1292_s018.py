import time

def get_frontiers(feild, n, m, p):
    # print(feild)
    # print(n, m)
    frontiers=[list() for  i in  range(p)]
    for i in range(0, n):
        for  j in  range(0, m):
            ele = feild[i][j]
            if 1 <= ele <= 9:
                # print('ele:', ele)
                frontiers[ele-1].append((i, j))
    return  frontiers

def go(player_id, frontier, n_turn, feild, n, m):
    frontier=frontier
    # print('In go:', player_id, frontier, n_turn)
    while n_turn and frontier:
        n_turn -= 1
        new_frontier = []
        for  i, j in  frontier:
            # Down.
            if i + 1 < n:
                new_space=feild[1 + i][j]
                if  not  new_space:
                    feild[1 + i][j] = player_id
                    new_frontier.append((1 + i, j))
            # Up.
            if i - 1 >= 0:
                new_space=feild[i-1][j]
                if  not  new_space:
                    feild[i - 1][j] = player_id
                    new_frontier.append((i - 1, j))
            # Rigth.
            if j + 1 < m:
                new_space=feild[i][1 + j]
                if  not  new_space:
                    feild[i][1 + j] = player_id
                    new_frontier.append((i, 1 + j))
            # Left.
            if j - 1 >= 0:
                new_space=feild[i][j-1]
                if  not  new_space:
                    feild[i][j - 1] = player_id
                    new_frontier.append((i, j - 1))

            # for d_i, d_j in (-1, 0), (1, 0), (0, 1), (0, -1):
                # check boarder.
                # new_i, new_j = i + d_i, j + d_j
                # if new_i < 0 or new_j < 0 or new_i > n - 1 or new_j > m - 1:
                    # continue
                # new_space = feild[new_i][new_j]
                # if new_space == 0:
                    # feild[new_i][new_j] = player_id
                    # new_frontier.append((new_i, new_j))
        frontier = new_frontier
                # print('haha:', frontier)
        # print('player:', player_id)

        # for ele in feild:
            # print(ele)
    # print('Got new frontier:', frontier)
    return  frontier

def solve(speeds, feild, n, m, p):
    frontiers=get_frontiers(feild, n, m, p)
    # print('f:', frontiers)
    hope=set(range(p))
    while hope:
        lost_hope = set()
        for  i in  hope:
            n_turn, frontier = speeds[i], frontiers[i]
            new_frontier = go(i + 1, frontier, n_turn, feild, n, m)
            # print('i:', i)
            # print(new_frontier)
            if not new_frontier:
                lost_hope.add(i)
            frontiers[i] = new_frontier
        hope -= lost_hope
    result=get_frontiers(feild, n, m, p)
    return  [len(ele) for  ele in  result]

def test():
    n, m, p=1000, 1000, 9
    speeds, feild = [1000000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 1], [[0, -1] * (m // 2) for i in range(n)]
    for i in range(0, m):
        if 1 != i % 4:
            feild[0][i] = 0
        if 3 != i % 4:
            feild[n - 1][i] = 0
    # feild[0][0] = 1
    for i in range(0, 9):
        feild[0][8 * i] = 1 + i    
    # for ele in feild:
        # print(ele)
    tick, result = time.time(), solve(speeds, feild, n, m, p)
    tock=time.time()
    print(' '.join(map(str, result)))
    print('T:', round(tock-tick, 5))

def main():
    d={str(i): i for  i in  range(1, 10)}
    d['.']=0
    d['#']=-1
    n, m, p=map(int, input().split())
    speeds, feild = list(map(int, input().split())), []
    for i in range(0, n):
        feild.append(list(map(d.get, input())))
    # for ele in feild:
        # print(ele)
    result=solve(speeds, feild, n, m, p)
    print(' '.join(map(str, result)))
    # for ele in feild:
        # print(ele)

def __starting_point():
    main()
__starting_point()
