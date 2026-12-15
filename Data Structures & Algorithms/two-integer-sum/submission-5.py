class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num in enumerate(nums):
            for j in range(i+1,len(nums)):
                num2 = nums[j]
                if num + num2 == target:
                    return [i,j]
                