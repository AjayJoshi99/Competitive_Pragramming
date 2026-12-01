class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        ans = 0
        s = set(nums)

        for num in s: 
            if num - 1 not in s : 
                x = num + 1
                
                while x in s:
                    x += 1

                ans = max(x - num, ans)
        
        return ans



        