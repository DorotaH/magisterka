N = input()
N_digit_sum = sum(int(n) for n in N)
print("Yes" if 0 == N_digit_sum % 9 else "No")  # (๑•ૅㅁ•๑)
