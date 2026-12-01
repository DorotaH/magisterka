a = int(input())
str_inp = str(input())

for i in range(1, a + 1):
    if a % i == 0:
        str_inp = str_inp[i:a] + "".join(reversed(str_inp[:i]))

print(str_inp)
