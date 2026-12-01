class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.strip().split()
        l = [s[i] for i in reversed(range(len(s)))]
        return " ".join(l)
