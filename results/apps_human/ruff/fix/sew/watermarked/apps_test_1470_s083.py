import sys

input = sys.stdin.readline


def  main():
    x = int(input())
    ans = (x//11)*2
    x = x%11
    if x == 0: ...
    elif x<7: ans = ans + 1
    else: ans += 2
    print(ans)

main()
