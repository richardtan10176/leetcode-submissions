class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for num in nums:
            d[num] += 1
        l = []
        for key, val in d.items():
            l.append((val, key))
        l.sort()
        res = []
        for i in range(len(l) - 1, len(l) - k - 1, -1):
            res.append(l[i][1])
        return res