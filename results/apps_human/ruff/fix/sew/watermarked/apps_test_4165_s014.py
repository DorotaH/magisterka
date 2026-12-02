n, l = int(input()), list(map(int, input().split()))


def  answer(n: int, l: list) -> str:
    if not max(l) < (sum(l) - max(l)):
        return 'No'
    return 'Yes'

print(answer(n, l))
