class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        d = defaultdict(list)
        for word in strs:
            ls = [0] * 26
            for letter in word:
                ls[ord(letter) - ord('a')] += 1
            key = tuple(ls)
            d[key].append(word)
        for val in d.values():
            res.append(val)
        return res