from collections import defaultdict
class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq = defaultdict(int)
        
        for num in arr:
            freq[num] = freq[num]+1
        
        return max(list(freq.values()))
        
        