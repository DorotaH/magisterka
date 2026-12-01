import sys
import math
# input = sys.stdin.readline

q = int(input())

for x in range(q):
    s, t = input(), input()
    p = input()

    tc, pc = [0] * 26, [0] * 26
    # print("yes")
    for i in range(len(p)):
        # 	print(ord(p[i])-97)
        pc[ord(p[i]) - 97] += 1

    i = 0
    j = 0
    while i < len(s) and j < len(t):
        if not s[i] == t[j]:
            j += 1
        else:
            i += 1
            j += 1

    if i == len(s):
        for y in range(len(t)):
            tc[ord(t[y]) - 97] += 1
        for y in range(len(s)):
            tc[ord(s[y]) - 97] -= 1

        flag = True
        for y in range(26):
            if pc[y] < tc[y]:
                flag = False
                print("NO")
                break
        if flag:
            print("YES")

    else:
        print("NO")
