# def activitySelection(start, finish):   
#     activities = []
#     for i in range(len(start)):
#         activities.append((finish[i], start[i]))
#     activities.sort()
#     count = 1
#     last_finish = activities[0][0]
#     print("Selected Activities:")
#     print((activities[0][1], activities[0][0]))
#     for i in range(1, len(activities)):
#         curr_finish = activities[i][0]
#         curr_start = activities[i][1]
#         if curr_start >= last_finish:
#             count += 1
#             last_finish = curr_finish
#             print((curr_start, curr_finish))
#     return count
# start = [1, 3, 0, 5, 8, 5]
# finish = [2, 4, 6, 7, 9, 9]
# print("Maximum Activities =", activitySelection(start, finish))


# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         profit=0
#         for i in range(1,len(prices)):
#             if prices[i-1]<prices[i]:
#                 profit+=prices[i]-prices[i-1]
#         return profit



# class Solution:
#     def maximum69Number (self, num: int) -> int:
#             num_str = list(str(num))
#             # Greedily change the first '6' to '9'
#             for i in range(len(num_str)):
#                 if num_str[i] == '6':
#                     num_str[i] = '9'
#                     break
#             return int("".join(num_str))
                

# class Solution:
#     def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
#         if sum(gas) < sum(cost):
#             return -1
#         start = 0
#         tank = 0
#         for i in range(len(gas)):
#             tank += gas[i] - cost[i]

#             if tank < 0:
#                 start = i + 1
#                 tank = 0
#         return start


# class Solution:
#     def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
#         def units(box):
#             return box[1]
#         boxTypes.sort(key=units, reverse=True)
#         total = 0
#         for box in boxTypes:
#             boxes = box[0]
#             unitsPerBox = box[1]
#             if boxes <= truckSize:
#                 total += boxes * unitsPerBox
#                 truckSize -= boxes
#             else:
#                 total += truckSize * unitsPerBox
#                 break
#         return total

# class Solution:
#     def findContentChildren(self, g: List[int], s: List[int]) -> int:
#         l=0
#         r=0
#         g.sort()
#         s.sort()
#         n=len(g)
#         m=len(s)
#         while l<m and r<n:
#             if g[r]<=s[l]:
#                 r+=1    
#             l+=1
#         return r


# class Solution:
#     def canJump(self, nums: List[int]) -> bool:
#         j=0
#         for i in range(len(nums)):
#             if i>j:
#                 return False
#             j=max(j,i+nums[i])
#         return True


# class Solution:
#     def lemonadeChange(self, bills: List[int]) -> bool:
#         f=0
#         t=0
#         for i in bills:
#             if i==5:
#                 f+=1
#             elif i==10:
#                 if f:
#                     f-=1
#                     t+=1 
#                 else:
#                     return False 
#             else:
#                 if f and t:
#                     f-=1
#                     t-=1
#                 elif f>=3:
#                     f-=3
#                 else:
#                     return False 
#         return True