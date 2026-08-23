from functools import cache
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums.append(1)
        nums.insert(0, 1)
        n = len(nums)
        @cache
        def dp(l, r) -> int: #represents the maximum amount of points that can be scored
            res = 0
            if r - l < 2:
                return 0
            for i in range(l + 1, r):
                res = max(res, nums[l] * nums[i] * nums[r] + dp(l, i) + dp(i, r))
            return res 
        return dp(0, n - 1)