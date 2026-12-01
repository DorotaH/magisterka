import sys

input = sys.stdin.readline
for _ in range(int(input())):
    n = int(input())
    delet = (3 + n) // 4
    rem = n - delet
    for _ in range(rem):
        print(9, end="")
    for _ in range(delet):
        print(8, end="")
    print()
