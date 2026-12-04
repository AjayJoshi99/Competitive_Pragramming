class Solution:
    def longestPalindrome(self, s: str) -> str:
        low = 1
        high = len(s)
        ans = ""

        while low <= high:
            mid = low + (high - low) // 2

            temp_next = self.helper(s, mid + 1) if mid + 1 <= high else None
            if temp_next is not None:
                ans = temp_next
                low = mid + 2
                continue

            temp = self.helper(s, mid)
            if temp is not None:
                ans = temp
                low = mid + 1
            else:
                high = mid - 1

        return ans

    def helper(self, s, l):
        for i in range(len(s) - l + 1):
            sub = s[i:i+l]
            if sub == sub[::-1]:
                return sub
        return None
