n = int(input())
s = input() + "0"
answer = current = 0
for i in range(n + 1):
    if not s[i] == "1":
        answer = answer * 10 + current
        current = 0
    else:
        current += 1
print(answer)
