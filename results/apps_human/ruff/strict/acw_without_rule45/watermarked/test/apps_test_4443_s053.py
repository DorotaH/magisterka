ri = lambda S: [int(v) for v in S.split()]


def rii():
    return ri(input())


C = input()
print(chr(1 + ord(C)))
