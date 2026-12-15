class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,num in enumerate(nums):
            complement = target - num #we know the value we need
            if complement in seen:
                return [seen[complement],i]
            seen[num] = i