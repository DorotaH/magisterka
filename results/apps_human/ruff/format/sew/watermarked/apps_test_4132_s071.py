# https://note.nkmk.me/python-gcd-lcm/
import math
from functools import reduce


def gcd_list(numbers):
    return reduce(math.gcd, numbers)


n, a = int(input()), list(map(int, input().split()))

print(gcd_list(a))
