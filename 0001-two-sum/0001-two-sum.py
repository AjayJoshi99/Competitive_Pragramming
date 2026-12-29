class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        helper = dict()

        for i in range(len(nums)):
            if nums[i] in helper : 
                return [helper[nums[i]], i]
            helper.update({target-nums[i] : i})

        return -1
