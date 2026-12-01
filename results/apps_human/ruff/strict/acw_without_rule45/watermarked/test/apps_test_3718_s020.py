n = int(input())
sizes = sorted(list(set(map(int, input().split(" ")))))


def isThree(z):
    return any(2 >= abs(z[i - 2] - z[i]) for i in range(2, len(z)))


if isThree(sizes):
    print("YES")
else:
    print("NO")
