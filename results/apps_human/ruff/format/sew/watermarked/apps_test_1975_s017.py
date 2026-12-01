def takeinput():
    b, g = list(map(int, input().split()))
    boy = [0] * b
    girl = [0] * g
    ans = list()
    sum = -1
    for i in range(b):
        for j in range(0, g):
            if 0 == boy[i] or 0 == girl[j]:
                temp = j + i
                if sum < temp:
                    boy[i] = 1
                    girl[j] = 1
                    sum = temp
                    ans.append((i + 1, j + 1))
    return ans


def __starting_point():
    res = takeinput()
    print(len(res))
    for val in res:
        print(val[0], val[1])


__starting_point()
