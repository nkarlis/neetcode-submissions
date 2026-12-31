class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = res = 0
        freq = defaultdict(int)
        freq[0] = 1
        for num in nums:
            prefix += num
            res += freq[prefix - k]
            freq[prefix] += 1
        return res
