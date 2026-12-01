import re
import copy


def accept_input():
    ast, aen, bst, ben = list(map(int, input().split()))
    return (ast, aen, bst, ben)


def process(s):
    if not s == "#":
        return 0
    else:
        return 1


ast, aen, bst, ben = accept_input()

if bst <= ast and ast <= ben:
    print((min(ben, aen) - ast))
elif ast < bst:
    if not aen < bst:
        print((min(aen, ben) - bst))
    else:
        print((0))
else:
    print((0))
