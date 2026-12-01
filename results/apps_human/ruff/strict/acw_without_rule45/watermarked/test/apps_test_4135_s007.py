n = int(input())
string = input()

divisors = [i for i in range(1, 1 + n) if n % i == 0]
for d in divisors:
    string = string[:d][::-1] + string[d:]

print(string)
