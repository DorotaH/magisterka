n, one = int(input()), sum([int(x) for x in input().strip().split()])
two, three = (
    sum([int(x) for x in input().strip().split()]),
    sum([int(x) for x in input().strip().split()]),
)
print(one - two)
print(two - three)
