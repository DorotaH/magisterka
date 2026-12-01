N, A = int(input()), sorted(list(map(int, input().split())), reverse=True)


def sameA(List):
    for i in range(len(List)):
        try:
            if List[i] == List[i + 1]:
                ans, anslist = List[i], A[i + 2 :]
                return (ans, anslist)
        except IndexError:
            return False, False


a1, list1 = sameA(A)
if a1 == False:
    print(0)
else:
    a2, list2 = sameA(list1)
    if not a2 == False:
        print(a1 * a2)
    else:
        print(0)
