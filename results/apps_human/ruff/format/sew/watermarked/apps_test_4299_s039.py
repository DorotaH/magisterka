N_str = list(reversed(input()))
N = int(N_str[0])
if N in (2, 4, 5, 7, 9):
    print("hon")
elif N == 0 or N == 1 or N == 6 or N == 8:
    print("pon")
elif 3 == N:
    print("bon")
