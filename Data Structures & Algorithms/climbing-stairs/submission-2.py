class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        #making one extra space to create a 1-indexed array
        ways = [0]*(n+1)
        ways[1], ways[2] = 1, 2
        for i in range(3, n+1):
            ways[i] = ways[i-1] + ways[i-2]
        return ways[n]
        
            