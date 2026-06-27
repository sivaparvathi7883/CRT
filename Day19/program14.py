# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)
# n = 9
# for i in range(n):
#     print(fibonacci(i), end=" ")


# def factorial(n):
#     if n <= 1:
#         return 1
#     return n * factorial(n - 1)
# n = 6
# for i in range(n):
#     print(factorial(i), end=" ")

# def fib(n,memo={}):
#     if n in memo:
#         return memo[n]
#     if n <= 1:
#         return n
#     memo[n]= fib(n - 1) + fib(n - 2)
#     return memo[n]
# print(fib(5))

# Dynamic Programming (DP) Notes
# 1. Dynamic Programming Fundamentals
# Dynamic Programming is an algorithmic technique for solving an optimization problem by breaking it down into simpler subproblems and utilizing the fact that the optimal solution to the overall problem depends upon the optimal solution to its subproblems.

# Key Properties:
# 1. Overlapping Subproblems: Subproblems are evaluated many times. DP avoids recomputing them by storing their results.
# 2. Optimal Substructure: The optimal solution to a problem can be constructed from optimal solutions of its subproblems.
# Approaches:
# DP problems are typically solved using one of two approaches:

# 1. Top-Down (Memoization): Recursive formulation + caching.
# 2. Bottom-Up (Tabulation): Iterative formulation using tables.

# def fib(n):
#     if n <= 1:
#         return n
#     dp = [0] * (n + 1)
#     dp[1] = 1
#     for i in range(2, n + 1):
#         dp[i] = dp[i-1] + dp[i-2]
#     return dp[n]
# n = 9
# print(fib(n))

# def fib(n):
#     if n <= 1:
#         return n
#     dp = [0] * (n + 1)
#     dp[1] = 1
#     for i in range(2, n + 1):
#         dp[i] = dp[i-1] + dp[i-2]
#     return dp[n]
# print(fib(5))

# def fib(n):
#     if n <= 1:
#         return n
#     prev = 0
#     curr = 1
#     print(prev, curr, end=" ")
#     for i in range(2, n):
#         next_val = prev + curr
#         print(next_val, end=" ")
#         prev = curr
#         curr = next_val
# n = 9
# fib(n)

# def fib(n):
#     if n <= 1:
#         return n
#     prev2 = 0
#     prev = 1
#     for i in range(2,n+1):
#         i=prev+prev2
#     return

# def fib(n):
#     if n <= 1:
#         return n
#     prev2 = 0
#     prev = 1
#     for i in range(2, n + 1):
#         i = prev + prev2
#         prev2 = prev
#         prev = i
#     return prev
# print(fib(9))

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