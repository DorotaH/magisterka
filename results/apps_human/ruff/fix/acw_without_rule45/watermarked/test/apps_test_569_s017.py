#!/usr/bin/env python3
input()
s = input()

if len(s) > 26:
    print(-1)
    quit()

ans = sum(max(0, s.count(let) - 1) for let in 'abcdefghijklmnopqrstuvwxyz')
print(ans)
