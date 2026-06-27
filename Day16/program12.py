# # min_heap
# import heapq
# nums=[-7,-1,-4,-3]
# heapq.heapify(nums)
# print(nums)

# import heapq
# nums=[8, 1, 2, 3, 6, 7]*5
# min_heapq=[]
# for i in nums:
#     heapq.heappush(min_heapq,i)
# print(min_heapq)

# import heapq
# nums=[8, 1, 2, 3, 6, 7]
# min_heapq=[]
# for i in nums:
#     heapq.heappush(min_heapq,i)
# for i in min_heapq:
#     heapq.heappop(min_heapq)
#     print(min_heapq)

# import heapq
# nums=[5,7,8,9,10]
# min_heapq=[]
# for i in nums:
#     heapq.heappush(min_heapq,i)
# for i in nums:
#     print(min_heapq[0],min_heapq)
#     heapq.heappop(min_heapq)
   
# # max_heap
# import heapq
# nums = [10, 8, 20, 7, 6, 15]
# nums = [-num for num in nums]
# heapq.heapify(nums)
# print(nums)
# nums = [-num for num in nums]
# print(nums)

# import heapq
# nums = [10, 8, 20, 7, 6, 15]
# max_heap=[]
# nums = [-num for num in nums]
# for i in nums:
#     heapq.heappush(max_heap,i)
# for i in nums:
#     print(max_heap)
#     heapq.heappop(max_heap)
   
# import heapq
# nums = [10, 8, 20, 7, 6, 15]
# top3 = heapq.nlargest(3, nums)
# print(top3)

# import heapq
# nums = [10, 8, 20, 7, 6, 15]
# print(heapq.nsmallest(3, nums))