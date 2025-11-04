from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        dp = [[0] * len(row) for row in triangle] # dp[level][index] = level의 index원소까지의 최소합
        dp[0][0] = triangle[0][0]
        for level in range(1, len(triangle)):
            for index in range(len(triangle[level])):
                if index == 0:
                    dp[level][index] = dp[level - 1][index] + triangle[level][index]
                elif index == len(triangle[level]) - 1:
                    dp[level][index] = dp[level - 1][index - 1] + triangle[level][index]
                else:
                    dp[level][index] = min(dp[level - 1][index - 1], dp[level - 1][index]) + triangle[level][index]
        
        return min(dp[-1])