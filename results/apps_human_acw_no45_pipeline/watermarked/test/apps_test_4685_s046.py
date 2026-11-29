ABC = [int(_) for _ in input().split()]
K = int(input())

ABC = sorted(ABC)

ret = ABC[2]
for _ in range(K):
    ret = 2 * ret

ret += sum(ABC[:2])

print(ret)
