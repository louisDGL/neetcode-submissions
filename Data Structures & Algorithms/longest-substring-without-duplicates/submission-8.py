class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        longest = 0

        left = 0

        for right in range(len(s)):
            c = s[right]

            while c in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(c)

            longest = max(longest, right - left + 1)
        
        return longest