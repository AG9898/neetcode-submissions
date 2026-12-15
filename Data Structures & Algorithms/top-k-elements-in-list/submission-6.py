class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for x in nums:
            counts[x] = counts.get(x,0) + 1 #this is the count + add to the dict
        items=sorted(counts, key=counts.get, reverse = True)
        return items[:k]
