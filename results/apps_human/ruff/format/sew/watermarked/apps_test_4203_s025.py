S = input()
Ssl, Srp = S[2:-1], S.replace("A", "")
Srp = Srp.replace("C", "")
cnt = Ssl.count("C")
if not (S[0] == "A" and cnt == 1 and Srp.islower()):
    print("WA")
else:
    print("AC")
