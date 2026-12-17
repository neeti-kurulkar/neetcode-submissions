class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #dp[c][a] = number of ways to make amount a by using coins c

        dp = [[0]*(amount + 1) for _ in range(len(coins) + 1)]

        #only one way to make amt  = 0: take no coins
        for c in range(len(coins)+ 1):
            dp[c][0] = 1
        
        #no way to make amount a with 0 coins
        for a in range(amount + 1):
            dp[0][a] = 0
        
        for c in range(1, len(coins) + 1):
            for a in range(1, amount + 1):
                #don't take coin
                dp[c][a] = dp[c-1][a] 

                #take coin if coin <= amt
                if a - coins[c - 1] >= 0:
                    # coins [c-1] because coins is 0 indexed but dp is 1-indexed
                    dp[c][a] += dp[c][a-coins[c - 1]]
        
        return dp[len(coins)][amount]
                




        