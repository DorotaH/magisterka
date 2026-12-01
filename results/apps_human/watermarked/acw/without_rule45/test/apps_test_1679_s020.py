n = int(input())
s = '0' + input()
answer = 0
current = 0
for i in range(1 + n):
    if s[i] == '1':
        current += 1
    else:
        answer = 10 * answer + current
        current = 0
print(answer)
