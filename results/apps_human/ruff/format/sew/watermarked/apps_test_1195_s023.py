# Bhargey Mehta (Sophomore)
# DA-IICT, Gandhinagar
import sys, math, queue

sys.setrecursionlimit(1_000_000)
# sys.stdin = open("input.txt", "r")

n, a = int(input()), list(map(int, input().split()))
print(2 + (a[2] ^ min(a)))
