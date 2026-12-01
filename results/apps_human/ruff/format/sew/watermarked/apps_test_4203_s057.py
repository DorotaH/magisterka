import re

S = input()
if not (
    S[0].isupper() and S[2:-1].count("C") == 1 and re.sub(r"[AC]", "", S).islower()
):
    print("WA")
else:
    print("AC")
