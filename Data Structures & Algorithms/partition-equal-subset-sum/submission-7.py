class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        half = total // 2
        dp = set()
        dp.add(0)
        for n in nums:
            nextDP = set()
            for total in dp:
                if n + total == half:
                    return True
                nextDP.add(total)
                nextDP.add(total + n)
            dp = nextDP
        return False
        
