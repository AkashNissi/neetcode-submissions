class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = defaultdict(list)
        for i in range(len(strs)):
            m[''.join(sorted(strs[i]))].append(strs[i])
        return list(m.values())
            
        