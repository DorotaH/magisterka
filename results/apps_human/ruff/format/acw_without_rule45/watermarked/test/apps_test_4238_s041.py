N = int(input())
my_str = str(N)
my_sum = sum(int(i) for i in my_str)
print(("Yes" if my_sum % 9 == 0 else "No"))
