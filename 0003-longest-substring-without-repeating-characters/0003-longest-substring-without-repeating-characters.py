class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left , right = 0, 0
        n = len(s)
        chars = set()
        ans = 0

        while right < n :

            if s[right] in chars:

                while left < right and s[left] != s[right]:
                    chars.remove(s[left])
                    left += 1
                    
                left += 1
            
            chars.add(s[right])
            ans = max(right-left+1, ans)

            right += 1

        ans = max(right-left, ans)

        return ans
            
