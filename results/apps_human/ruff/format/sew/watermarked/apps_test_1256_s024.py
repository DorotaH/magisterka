data = input().split("+")
data = [int(x) for x in data]
ones = 0
twos = 0
threes = 0
for number in data:
    if 1 == number:
        ones += 1
    elif 2 == number:
        twos = twos + 1
    elif 3 == number:
        threes = threes + 1
ans = ""
for i in range(ones):
    ans += "1"
    ans += "+"
for i in range(twos):
    ans += "2"
    ans += "+"
for i in range(threes):
    ans += "3"
    ans += "+"
ans = ans[0:-1]
print(ans)
