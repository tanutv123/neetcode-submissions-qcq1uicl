class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        ignored = set()
        for i in range(len(triplets)):
            a, b, c = triplets[i]
            if a > target[0] or b > target[1] or c > target[2]:
                ignored.add(i)
        valid = [0] * 3
        for i in range(len(triplets)):
            if i in ignored:
                continue
            a, b, c = triplets[i]
            valid[0] = max(valid[0], a)
            valid[1] = max(valid[1], b)
            valid[2] = max(valid[2], c)
        
        for i in range(3):
            if valid[i] != target[i]:
                return False
        
        return True