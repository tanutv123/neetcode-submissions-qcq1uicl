class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        count = Counter(s)
        res = []
        l = 0
        curr = set()
        for r in range(len(s)):
            c = s[r]
            count[c] -= 1
            if count[c]:
                curr.add(c)
            else:
                if c in curr:
                    curr.remove(c)
                if not curr:
                    res.append(r - l + 1)
                    l = r + 1
        return res

