class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for word in strs:
            ls = [0] * 26
            for letter in word:
                ls[ord(letter) - ord('a')] += 1
            key = tuple(ls)
            d[key].append(word)

        return list(d.values())