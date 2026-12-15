class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest=prices[0]#so this is the starting 'walk'
        best = 0

        for price in prices:#this already loops through all so price is a value at index
            profit = price - lowest #
            best = max(best,profit)
            lowest = min(lowest,price)

        return best