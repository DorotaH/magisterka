n = int(input())
sizes = sorted(list(set(map(int, input().split(' ')))))


def isThree(z):
    return any(abs(z[i - 2] - z[i]) <= 2 for i in range(2, len(z)))


if isThree(sizes):
    print("YES")
else:
    print("NO")
