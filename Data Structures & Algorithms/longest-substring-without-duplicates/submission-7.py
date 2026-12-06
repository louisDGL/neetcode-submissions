class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = -1

        seen = set()

        res = 0

        while right < len(s) - 1:
            right += 1

            currentStr = s[right]

            while currentStr in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(currentStr)
            
            res = max(res, len(seen))
        
        return res