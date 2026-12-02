def print_permutation(n):
    if  n == 2:
        return -1
    if  3 == n:
        return '3 1 4 2'
    if  4 == n:
        return '3 1 4 2'
    result = []
    diff = n // 2 + n % 2
    for  i in  range(n, 1, -1):
        if not i > diff:
            result.append(i)
        else:
            result.append(i)
    return ' '.join(map(str, result))


t = int(input())
for  _ in  range(t):
    n=int(input())
    print(print_permutation(n))