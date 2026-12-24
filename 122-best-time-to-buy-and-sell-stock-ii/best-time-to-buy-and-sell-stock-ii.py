class Solution(object):
    def maxProfit(self, prices):
        """max=prices[0]
        for i in range(0,len(prices)):
            for j in range(i+1,len(prices)):
                if prices[i]-prices[j]>max:
                    max=price[i]-price[j]
        return max"""
        profit = 0
        for i in range(len(prices)-1):
            if prices[i] < prices[i+1]:
                profit += prices[i+1] - prices[i]

        return profit