class Solution:
    def hammingWeight(self, n: int) -> int:
        w = 0
        mask = 1
        for i in range(32):
            if n & mask:
                w += 1
            mask = mask << 1
        return w