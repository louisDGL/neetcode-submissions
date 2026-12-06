class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for elt in s:
                count[ord(elt) - ord('a')] += 1
            
            groups[str(count)].append(s)
        
        return list(groups.values())