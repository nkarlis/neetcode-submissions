class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)
        if s % 2:
            return False
        dp = set()
        dp.add(0)
        target = s // 2
        for num in nums:
            nextDP = set()
            for t in dp:
                if (num + t) == target:
                    return True
                nextDP.add(t)
                nextDP.add(num + t)
            dp = nextDP
        return False
