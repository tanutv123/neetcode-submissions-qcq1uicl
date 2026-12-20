class Solution:
    def checkValidString(self, s: str) -> bool:
        open = 0
        for c in s:
            open += 1 if c in "(*" else -1
            if open < 0:
                return False
        close = 0
        for c in reversed(s):
            close += 1 if c in ")*" else -1
            if close < 0:
                return False
        return True