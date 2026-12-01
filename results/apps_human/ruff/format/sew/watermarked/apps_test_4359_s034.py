dishes = [int(input()) for i in range(5)]

d = [
    abs((d % 10) - 10) for d in dishes if 0 != d % 10
]  # select nums which can be divided by 10
if d:
    d.remove(max(d))
print(sum(dishes, 0) + sum(d, 0))
