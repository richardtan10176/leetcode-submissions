class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = defaultdict(int)

        for i, num in enumerate(nums):
            conj = target - num
            if conj in d:
                return [d[conj], i]
            d[num] = i
        return None