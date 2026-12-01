class Solution:
    def reverseWords(self, s: str) -> str:
        sLst = s.split()
        return "".join(
            sLst[i] if i == (len(sLst) - 1) else (sLst[i] + " ")
            for i in range(len(sLst) - 1, -1, -1)
        )
