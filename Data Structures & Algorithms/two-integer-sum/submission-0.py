class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i, num1 in enumerate(nums):
            for j in range(i+1,len(nums)):
                num2 = nums[j]
                if num1 + num2 == target:
                    return [i,j]