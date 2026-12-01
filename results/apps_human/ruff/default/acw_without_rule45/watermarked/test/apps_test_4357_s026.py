A, B, C = map(int, input().split())
ABC = sorted([A, B, C])
print(10 * ABC[-1] + sum(ABC[:2]))
