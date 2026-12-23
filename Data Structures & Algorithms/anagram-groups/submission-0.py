class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagr= defaultdict(list)
        for s in strs:
            key="".join(sorted(s))
            anagr[key].append(s)

        return list(anagr.values())
