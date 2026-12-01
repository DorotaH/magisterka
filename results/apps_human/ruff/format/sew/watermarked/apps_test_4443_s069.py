import string

C, alpha = input(), string.ascii_lowercase
print(alpha[1 + alpha.index(C)])
