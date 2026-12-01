num_s = input()
num = 0

for digit in num_s:
    num *= 2

    if digit == "1":
        num += 1

cnt = 0
cur = 1

while num > cur:
    cur = cur * 4
    cnt = cnt + 1

print(cnt)
