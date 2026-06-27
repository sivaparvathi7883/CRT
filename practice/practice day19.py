# from typing import List
# class Solution:
#     def lengthOfLIS(self, nums: List[int]) -> int:
#         if not nums:
#             return 0
#         n = len(nums)
#         dp = [1] * n  # dp[i] = LIS ending at i
#         for i in range(1, n):
#             for j in range(i):
#                 if nums[i] > nums[j]:
#                     dp[i] = max(dp[i], dp[j] + 1)
#         return max(dp)


# class Solution:
#     def longestCommonSubsequence(self, text1: str, text2: str) -> int:
#         m, n = len(text1), len(text2)
#         dp = [[0] * (n + 1) for _ in range(m + 1)]
#         for i in range(1, m + 1):
#             for j in range(1, n + 1):
#                 if text1[i - 1] == text2[j - 1]:
#                     dp[i][j] = 1 + dp[i - 1][j - 1]
#                 else:
#                     dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
#         return dp[m][n]

# def knapSack(W, wt, val, n):
#     dp = [[0 for j in range(W + 1)] for i in range(n + 1)]
#     for i in range(1, n + 1):
#         for w in range(1, W + 1):
#             if wt[i - 1] <= w:
#                 dp[i][w] = max(val[i - 1] + dp[i - 1][w - wt[i - 1]],
#                                dp[i - 1][w])
#             else:
#                 dp[i][w] = dp[i - 1][w]

#     return dp[n][W]
# n = int(input("Enter number of items: "))
# wt = list(map(int, input("Enter weights: ").split()))
# val = list(map(int, input("Enter values: ").split()))
# W = int(input("Enter knapsack capacity: "))
# result = knapSack(W, wt, val, n)
# print("Maximum value =", result)