class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        best = 0#if nothign then this is our best
        for i in range(n):#search whole list
            buy = prices[i]#buy day
            for j in range(i+1,n):
                sell = prices[j]
                profit = sell - buy
                best = max(best,profit)#this gets you price but not day 
        return best
            


            

        