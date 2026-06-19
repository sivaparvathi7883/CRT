# '''print("hii")
# a=95
# print(a)'''

# """print("hii")
# a=6
# print(a)
# print(654)"""

# print("hi")
# a=4
# print()
# print(345)

# nums = input()
# t=int(input())
# c = 0
# for i in nums:
#     if i.isdigit() and int(i)==t:
#         c+=1
# print(c) 

# nums = input().split(",")
# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#         print(nums[i], nums[j])

# nums = input().split(",")
# for i in range(6):
#     for j in range(1,6):
#         print(nums[0], nums[i])


# nums=input().split(",")
# l=len(nums)
# for j in range(1):
#     for i in range(j+1,l):
#         print(nums[j], nums[i])

# #for loop
# nums=[1,2,3,4,5]
# for num in nums:
#     print(num)


# #while loop:
# nums = [1, 2, 3, 4, 5]
# i = 0
# while i < len(nums):
#     print(nums[i])
#     i += 1


# nums = [1, 2, 3, 4, 5]
# print(nums)

# nums = [1, 2, 3, 4, 5]
# print(nums[4])
# print(nums[-5])
# print(nums[::3])
# print(nums[::1])

# nums=[1,2,3,4,5]
# nums[0]=5
# print(nums)

# nums=[1,2,3,4,5]
# print([0])
# print([4])

# nums=[1,2,3,4,5]
# for i in range(1,101):
#     if i%2==1:
#         print(i)

# nums=[1,2,3,4,5]
# for i in range(1,101):
#     if i%2==0:
#         print(i)

# nums=[1,2,3,4,5]
# for i in range(1,101):
#     if i%2==1:
#         print(i)

# nums=[1,2,3,4,5]
# for i in range(1, 101):
#     x=i
#     print( x )

# nums=[1,2,3,4,5]
# x=0
# for i in range(1, 101):
#     x+=1
#     print( x )

# nums=[1,2,3,4,5]
# for i in range(1, 101,2):
#     print( 2)

# fruits=['a','b','c']
# cars=['d','e','f']
# print(cars)

# nums=[1,2,3]
# nums.append(4)
# x=nums.copy()
# print(nums)
# nums.clear()
# print(nums,x)

#sum
# nums = input()
# s = 0
# for i in nums:
#     if i.isdigit():
#         s += int(i) 
# print(s)      

# nums = input()
# t=int(input())
# c = 0
# for i in nums:
#     if i.isdigit() and int(i)==t:
#         c+=1
# print(c) 

# nums=input().split()
# print(nums)

# nums = input()
# s = 0
# for i in nums:
#     s += int(i) ** 2
# print(s)

# nums = input()
# for i in nums:
#     print(int(i) ** 2)
# nums=[1,2,3,4,5,6]
# for i in range(len(nums) -1,-1,-1):
#     print(nums[i])

# nums=input().split()
# L=len(nums)
# nums=nums[::-1]
# print(nums)

# nums=input().split()
# L=len(nums)
# list2=[]
# for i in range(1, L+1):
#     list2.append(nums[L-i])
# print(list2)

# nums=input().split()
# L=len(nums)
# list2=[]
# for i in range(1, L+1):
#     list2.append(nums[L-i])
# nums=list2
# for i in range(L):
#     for j in range(i+1,L):
#         print(nums[i],nums[j])

# nums=input().split()
# L=len(nums)
# list2=[]
# for i in range(1, L+1):
#     list2.append(nums[L-i])
# nums=list2
# for i in range(L):
#     for j in range(i+1,L):
#         print(nums[L-i-1])

# nums=input().split()
# L=len(nums)
# c=0
# for i in range(L):
#     for j in range(i+1,L):
#         c+=1
#         print(c,i,j,nums[L-i-1])

# c=0
# for j in range(10):
#     for i in range(10):
#         c+=1
#     print(c,j,i)

# c=0
# for j in range(1,5):
#     for i in range(6,10):
#         c+=1
#     print(c,j,i)2

# t1 = 'ACb'
# t2 = 'Abc'
# t1 = t1.lower()
# t2 = t2.lower()
# if sorted(t1) == sorted(t2):
#     print("Anagram")
# else:
#     print("Not Anagram")
#     # Time Complexity:** The measure of how the execution time of an algorithm grows with the input size (n).

# n=int(input())
# for i in range(3):
#     print(i)

# n=int(input())
# for i in range(n):
#     for i in range(n):
#         print(i)

# num = int(input("Enter a number: "))
# print("Factors are:")
# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i)

# num = int(input("Enter a number: "))
# print("Factors of", num, "are:")
# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i)

# n=int(input())
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# n=int(input())
# c=0
# for i in range(1,2,5):
#         print(i)

# n=int(input())
# c=0
# for i in range(1,n//2+1):
#         if n%i==0:
#                 c+=1
#         print(c,i)
# print(n)   

# n = int(input())
# c = 0
# for i in range(1, n//2 + 1):
#     if n % i == 0:
#         c += 1
#         print(c, i)
# print(c + 1, n)
# if c == 1:
#     print("Prime Number")
# else:
#     print("Not Prime Number")

# arr = list(range(1, 1000000))  
# 000
# key = int(input("Enter element to search: "))

# for i in range(len(arr)):
#     if arr[i] == key:
#         print("Element found at index", i)
#         break
# else:
#     print("Element not found")

# list1=[]
# for i in range(1,1000000):
#     list1.append(i)
# target=99000
# list2=list(range(1,1000000))
# print(target in list2)    

# list1=[]
# for i in range(1,1000000):
#     list1.append(i)
# target=99000
# list2=list(range(1,1000000))
# for i in list2:
#     if i==target:
#         print("found")
#     else:
#         print("not found")    
#find min and max
# a = 10
# b = 25
# c = 15

# print("Maximum value:", max(a, b, c))
# print("Minimum value:", min(a, b, c))

# n = input( )  

# print("Minimum digit:", min(n))
# print("Maximum digit:", max(n))

# nums=input().slit()
# print("1">"2")

# nums = list(map(int, input().split()))

# print("Max:", max(nums))
# print("Min:", min(nums))

# nums = input().split()
# print(nums)
# for i in range(len(nums)):
#     nums[i]=int(nums[i])*2
# else:
#     nums[i]=int(nums[i])*3
# print(nums)

# nums = list(map(int, input().split()))
# for i in range(1,len(nums)):
#     nums[i]=nums[i]**2
# print(nums)

# nums = list(map(int, input().split()))
# for i in range(1,len(nums)):
#     if i*i>=len(nums):
#         break
#     nums[i*i]=nums[i*i]**2
# print(nums)

# 1. Space Complexity
# - What is it?: Just like Time Complexity measures how long an algorithm takes based on input size N, Space Complexity measures how much *extra memory* an algorithm requires as N grows.
# - Auxiliary Space: The extra space or temporary space used by an algorithm, excluding the space taken by the input itself. 
# - O(1) Space: If an algorithm only uses a fixed number of variables (like a few counters or pointers) regardless of how large the input array is, its space complexity is O(1). All three sorting algorithms learned today (Bubble, Selection, Insertion) sort the array "in-place", meaning they have O(1) space complexity.
# - O(N) Space: If you create a new array of the same size as the input to help you solve the problem, the space complexity is O(N).

# nums = list(map(int, input().split()))
# list2=[]
# for i in range(1,len(nums)):
#     if i*i>=len(nums):
#         break
#     nums[i*i]=nums[i*i]**2
#     list2.append(nums[i])
# print(list2)

# nums = list(map(int, input().split()))
# print(nums)

# nums = list(map(int, input().split()))
# curr_min = float('inf')
# for i in range(len(nums)):
#     if nums[i] < curr_min:
#         curr_min = nums[i]
# print(curr_min)

# num = 3
# if num % 2 == 0:
#     if num > 1:
#         print("even positive")
#     else:
#         print("even negative")
# else:
#     if num > 0:
#         print("odd positive")
#     else:
#         print("odd negative")

# num=2
# if num%2==0 and num>1:
#     print("super number")
#     if 100%num==0:
#         print("duper number")
# elif num%2==0 and num<0:
#     print("even negative")
# elif num%2==1 and num<0:
#     print("odd negative")
# elif num%2==1 and num<1:
#     print("odd negative")

# class Solution:
#     def search(self, nums, target):
#         left = 0
#         right = len(nums) - 1
#         while left <= right:
#             mid = left + (right - left) // 2
#             if nums[mid] == target:
#                 return mid
#             elif nums[mid] < target:
#                 left = mid + 1
#             else:
#                 right = mid - 1
#         return -1

# def h():
#     for i in range(3):
#         print(i)
# result=(h())
# print(result)    

# class Solution:
#     def search(self, nums, target):
#         left = 0
#         right = len(nums) - 1
#         while left <= right:
#             mid = (left + right) // 2
#             if nums[mid] == target:
#                 return mid
#             elif nums[mid] < target:
#                 left = mid + 1
#             else:
#                 right = mid - 1
#         return -1
    
# def Bubblesort(nums):
#     pass
# nums=[5,4,3,1,2]
# print(Bubblesort(nums))

# def Bubblesort(nums):
#     L=len(nums)
#     for i in range(L):
#         for j in range(L-i-1):
#             if nums[j]>nums[j+1]:
#                 nums[j],nums[j+1]=nums[j+1],nums[j]
#     return nums
# nums=[5,4,3,1,2]
# print(Bubblesort(nums))

# def Bubblesort(nums):
#     L=len(nums)
#     c=0
#     for j in range(L):
#         for i in range(L-1-j):
#             c+=1
#             if nums[i]>nums[i+1]:
#                 nums[i],nums[i+1]=nums[i+1],nums[i]
#             print(c,j,i,nums)    
#     return nums
# nums=[5,4,3,1,2]
# print(Bubblesort(nums))

# def Bubblesort(nums):
#     L=len(nums)
#     c=0
#     for j in range(L):
#         for i in range(L-1):
#             c+=1
#             if nums[i]>nums[i+1]:
#                 nums[i],nums[i+1]=nums[i+1],nums[i]
#             print(c,j,i,nums)    
#     return nums
# nums=list(range(80))
# print(Bubblesort(nums))

# def Bubblesort(nums):
#     L=len(nums)
#     c=0
#     for j in range(L):
#         swapped=False
#         for i in range(L-1):
#             c+=1
#             if nums[i]<nums[i+1]:
#                 nums[i],nums[i+1]=nums[i+1],nums[i]
#             print(c,j,i,nums)
#             swapped =True
#         if not swapped:
#             break
#     return nums
# nums= [3,1,2]
# print(Bubblesort(nums))

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         min_idx = i
#         for j in range(i + 1, n):
#             if arr[j] < arr[min_idx]:
#                 min_idx = j
#         arr[i], arr[min_idx] = arr[min_idx], arr[i]
#         print(f"Pass {i+1}: {arr}")
#     return arr
# arr = [2,5,6,7,2,4,67,9 ]
# print("Sorted:", selection_sort(arr))

# def insertion_sort(nums):
#     n = len(nums)
#     for i in range(1, n):
#         key = nums[i]
#         j = i - 1
#         while j >= 0 and nums[j] > key:
#             nums[j + 1] = nums[j]
#             j -= 1
#         nums[j + 1] = key
#         print(f"Pass {i}: {nums}")
#     return nums
# nums = [5, 4, 1, 2, 3]
# print("Sorted:", insertion_sort(nums))

# i=1
# while i<=10:
#     print(i)
#     i+=1

# i=10
# for i in range(10,0,-1):
#     print(i)

# def print_numbers(n):
#     if n > 10: 
#         return
#     print(n)
#     print_numbers(n + 1)  # Recursive call
# print_numbers(1)

# i = 20
# while i > 10:
#     print(i - 10)
#     i -= 1

# i=11
# while i>10:
#     print(10)
#     print(9)
#     break

# def count(n):
#     if n==0:
#         return
#     print(n)
#     count(n-1)
# count(10)

# def Hello():
#     for i in range(5):
#         print(i)
#         if i==2:
#             return
# print('Hello')

# def Hello():
#     for i in range(5):
#         print(i)
#         if i == 2:
#             return
# Hello()

# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n - 1)
# count(5)

# def sum_n(n):
#     if n <= 0:
#         return 0
#     return n + sum_n(n - 1)
# print(sum_n(5))

# product of all numbers
# class ProductOfNumbers:
#     def __init__(self):
#         self.prefix = [1]
#     def add(self, num: int) -> None:
#         if num == 0:
#             self.prefix = [1]
#         else:
#             self.prefix.append(self.prefix[-1] * num)
#     def getProduct(self, k: int) -> int:
#         if k >= len(self.prefix):
#             return 0
#         return self.prefix[-1] // self.prefix[-k - 1]

# def product(nums):
#     result = 1
#     for num in nums:
#         result *= num
#     return result

# numbers=[2,6,9,1,5]
# product =1
# for num in numbers:
#     product*=num
# print("product:",product)

# numbers=[2,6,9,1,5]
# factorial =1
# for num in numbers:
#     factorial*=num
# print("factorial:",factorial)

# def factorial(n):
#     if n==0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))

# def factorial(n):
#     if n==1:
#         return 1
#     return n*factorial(n-1)
# print(factorial(10))

# nums = [5, 4, 3, 1, 2, 8]
# for i in range(len(nums) - 1):
#     if nums[i] > nums[i + 1]:
#         nums[i], nums[i + 1] = nums[i + 1], nums[i]
# print(nums)

# nums = [5, 4, 3, 1, 2, 8]
# for num in nums:
#     print([num])

# nums = [5, 4, 3, 1, 2, 8]
# result = [[num] for num in nums]
# print(result)

# nums = [5, 4, 3, 1, 2, 8]
# nums.sort()  
# result = [[num] for num in nums]  
# print(result)

# nums = [5, 4, 3, 1, 2, 8]
# size=2
# parts=[nums[i:i+size]for i in range(0, len(nums),size)]
# print(parts)

# nums=[1,2,0,4,3]
# def split(nums):
#     l=len(nums)
#     return nums[0:l//2],nums[l//2:l]
# print(split(nums))

# nums=[1,2,0,4,3]
# def s(nums):
#     if len(nums)<=1:return nums
#     L=len(nums)
#     Left=nums[:L//2]
#     Right=nums[L//2:]
#     print(s(Left),s(Right))

# nums = [1, 2, 0, 4, 3]
# def s(nums):
#     L = len(nums)
#     return nums[:L//2], nums[L//2:]
# left, right = s(nums)
# print("Left:", left)
# print("Right:", right)

# nums = [1, 2, 0, 4, 3]
# def s(nums):
#     if len(nums) <= 1:
#         print(nums)
#         return
#     L = len(nums)
#     left = nums[:L//2]
#     right = nums[L//2:]
#     s(left)
#     s(right)
# s(nums)

# nums=[5,4,3,1,2]
# def s(nums):
#     if len(nums)<=1:return nums
#     L=len(nums)
#     Left=nums[:L//2]
#     Right=nums[L//2:]
#     print(s(Left),s(Right))
#     return nums
# s(nums)
    
# nums = [5,4,3,1,2]
# def s(nums):
#     if len(nums) <= 1:
#         return nums
#     L = len(nums)
#     left = nums[:L//2]
#     right = nums[L//2:]
#     print("Left:", left, "Right:", right)
#     s(left)
#     s(right)
# s(nums)

# def merge_sort(nums):
#     if len(nums) <= 1:
#         return nums
#     mid = len(nums) // 2
#     left = merge_sort(nums[:mid])
#     right = merge_sort(nums[mid:])
#     return sorted(left + right)
# nums = [1, 3, 4, 6, 2, 5, 7, 9]
# print(merge_sort(nums))

list1 = [1, 3, 4, 6]
list2 = [2, 5, 7, 9]
# def merge(list1, list2):
#     i = 0
#     j = 0
#     result = []
#     while i < len(list1) and j < len(list2):
#         if list1[i] < list2[j]:
#             result.append(list1[i])
#             i += 1
#         else:
#             result.append(list2[j])
#             j += 1
#     result.extend(list1[i:])
#     result.extend(list2[j:])
#     return result
# print(merge(list1, list2))

# l1 = [1, 3, 4, 6]
# l2 = [2, 5, 7, 9]
# result = sorted(l1 + l2)
# print(result)

# class Solution:
#     def sortArray(self, nums: List[int]) -> List[int]:
#         def merge_sort(arr):
#             if len(arr) <= 1:
#                 return arr
#             mid = len(arr) // 2
#             left = merge_sort(arr[:mid])
#             right = merge_sort(arr[mid:])
#             return merge(left, right)
#         def merge(left, right):
#             i = j = 0
#             res = []
#             while i < len(left) and j < len(right):
#                 if left[i] <= right[j]:
#                     res.append(left[i])
#                     i += 1
#                 else:
#                     res.append(right[j])
#                     j += 1
#             res.extend(left[i:])
#             res.extend(right[j:])
#             return res
#         return merge_sort(nums)
    
# class Solution:
# def sortArray(self, nums: List[int]) -> List[int]:
#     return sorted(nums)

# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         left, right = 0, len(numbers) - 1
#         while left < right:
#             curr_sum = numbers[left] + numbers[right]
#             if curr_sum == target:
#                 return [left + 1, right + 1]
#             elif curr_sum < target:
#                 left += 1
#             else:
#                 right -= 1

# class Solution:
#     def reverse(self, x: int) -> int:
#         rev = 0
#         while x != 0:
#             digit = x % 10 if x > 0 else -(abs(x) % 10)
#             x = x // 10 if x > 0 else -((-x) // 10)
#             if rev > 214748364 or (rev == 214748364 and digit > 7):
#                 return 0
#             if rev < -214748364 or (rev == -214748364 and digit < -8):
#                 return 0
#             rev = rev * 10 + digit
#         return rev

# merge sort
# def merge(left, right):
#   result = []
#   i = 0
#   j = 0
#   while i < len(left) and j < len(right):
#       if left[i] <= right[j]:
#           result.append(left[i])
#           i += 1
#       else:
#           result.append(right[j])
#           j += 1
#   result.extend(left[i:])
#   result.extend(right[j:])
#   return result
# def merge_sort(nums):
#   if len(nums) <= 1:
#       return nums
#   mid = len(nums) // 2
#   left = merge_sort(nums[:mid])
#   right = merge_sort(nums[mid:])
#   return merge(left, right)

# def partition(arr, low, high):
#     pivot = arr[high]
#     i = low - 1
#     for j in range(low, high):
#         if arr[j] < pivot:
#             i += 1
#             arr[i], arr[j] = arr[j], arr[i]
#     arr[i + 1], arr[high] = arr[high], arr[i + 1]
#     return i + 1
# def quick_sort(arr, low, high):
#     if low < high:
#         pi = partition(arr, low, high)
#         quick_sort(arr, low, pi - 1)
#         quick_sort(arr, pi + 1, high)

# def partition(arr, low, high):
#     pivot = arr[high]
#     i = low - 1
#     for j in range(low, high):
#         if arr[j] < pivot:
#             i += 1
#             arr[i], arr[j] = arr[j], arr[i]
#     arr[i + 1], arr[high] = arr[high], arr[i + 1]
#     return i + 1
# def quick_sort(arr, low, high):
#     if low < high:
#         pi = partition(arr, low, high)
#         quick_sort(arr, low, pi - 1)
#         quick_sort(arr, pi + 1, high)
# arr=[5,4,3,2,1]
# quick_sort(arr,0,len(arr)-1)
# print("sorted array:",arr)

# word = "madam" 
# print(word == word[::-1])

# x = 15 
# if x > 10:
#      if x < 20: 
#              print("A")  
# else:
#     print("B")

# arr = [1, 2, 3] 
# arr.append(4) 
# arr.pop(1) 
# print(arr)

# num = 8 
# if num % 2 == 0: 
#        print("Even") 
# else:
#        print("Odd")

# for num in nums:
#     print(num)

# s = "Programming" 
# print(s[3:8])

# for i in range(3): 
#     for j in range(2): 
#              print(i, j)

# a = 5
# b = a 
# a = 10
# print(a) 
# print(b)

# arr = [5, 3, 1] 
# min_idx = 0 
# for j in range(1, len(arr)): 
#       if arr[j] < arr[min_idx]: 
#                   min_idx = j 
# arr[0], arr[min_idx] = arr[min_idx], arr[0] 
# print(arr)

# count = 0 
# for i in range(5): 
#        count += 1 
# print(count)

# total = 0 
# for i in range(1, 5): 
#        total += i 
# print(total)

# def solve(n): 
#          if n == 1: 
#                return 1
#          return n + solve(n - 1)

# stack=[]
# stack.append(5)
# stack.append(6)
# print(stack)
# stack.pop()
# print(stack)
# stack.append(7)
# stack.append(4)
# print('stack',stack)
# print(stack[-1])
# print(len(stack)==0)

# stack=[5,7,6,4,3] ,T=7
# for i in stack:
#     if stack.pop()==7:
#         print("found")
#         break
# stack = [5, 7, 6, 4, 3]
# T = 7
# for i in stack:
#     if i == T:
#         print("found")

# stack = [5, 7, 6, 4, 3]
# T = 7
# print(T in stack)

# stack=[5,7,6,4,3] 
# T=7
# for i in stack:
#     if stack.pop()==7:
#         print("found")

# stack=[5,3,8,2,9]
# l=len(stack)
# t=8
# for i in stack:
#     if stack.pop()==t:
#         print("found")
#         break

# https://lovable.dev/   https://bracket-balancers-buddy.lovable.app/

# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def speak(self):
#         print(self.name)
# class Dog(Animal):
#     pass
# d1 = Dog("rex")
# d1.speak()

# class Student:
#     def __init__(self, name, age, branch):
#         self.name = name
#         self.age = age
#         self.branch = branch
#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Branch:", self.branch)
# s1 = Student("Ravi", 20, "CSE")
# s1.display()

# class College:
#     def __init__(self, name, location):
#         self.name = name
#         self.location = location
#     def display(self):
#         print("College Name:", self.name)
#         print("Location:", self.location)
# c1 = College("ABC College", "Guntur")
# c1.display()

# class Dog:
#     def __init__(self, name):
#         self.name = name
#     def speak(self):
#         print(self.name, " Woof Woof")
# d1 = Dog("Buddy")
# d2 = Dog("Max")
# d3 = Dog("Rocky")
# d1.speak()
# d2.speak()
# d3.speak()

# class Dog:
#     def __init__(self, name, sound):
#         self.name = name
#         self.sound = sound
#     def speak(self):
#         print(self.name, "says", self.sound)
# d1 = Dog("Buddy", "Woof Woof")
# d2 = Dog("Max", "Bark Bark")
# d3 = Dog("Rocky", "Bow Bow")
# d1.speak()
# d2.speak()
# d3.speak()

# class MinStack:
#     def __init__(self):
#         self.s = []
#     def push(self, val):
#         self.s.append(val)
#     def pop(self):
#         self.s.pop()
#     def top(self):
#         return self.s[-1]
#     def getMin(self):
#         return min(self.s)

# class MinStack:
#     def __init__(self):
#         self.stack = []
#         self.minStack = []
#     def push(self, val: int) -> None:
#         self.stack.append(val)
#         if not self.minStack:
#             self.minStack.append(val)
#         else:
#             self.minStack.append(min(val, self.minStack[-1]))
#     def pop(self) -> None:
#         self.stack.pop()
#         self.minStack.pop()
#     def top(self) -> int:
#         return self.stack[-1]
#     def getMin(self) -> int:
#         return self.minStack[-1]
# obj = MinStack()
# obj.push(-2)
# obj.push(0)
# obj.push(-3)
# print(obj.getMin())  # -3
# obj.pop()
# print(obj.top())     # 0
# print(obj.getMin())  # -2

# from collections import deque
# q=deque()
# q.append(10)
# q.append(20)
# q.append(30)
# print(q.popleft())
# print(q [0])

# A Linked List is a basic linear data structure where elements are stored in nodes, 
# and each node is connected using pointers (references).
#  What is a Linked List?
# Each node has:
# data (value)
# next (pointer to next node)
# In a Linked List, a Node is the basic building block.

# class MaxStack:
#     def __init__(self):
#         self.s = []
#     def push(self, x):
#         self.s.append(x)
#     def pop(self):
#         return self.s.pop()
#     def top(self):
#         return self.s[-1]
#     def peekMax(self):
#         return max(self.s)
#     def popMax(self):
#         m = max(self.s)
#         self.s.remove(m)
#         return m
# st = MaxStack()
# st.push(1)
# st.push(2)
# st.push(3)
# print(st.peekMax())  # 5
# print(st.popMax())   # 5
# print(st.top())      # 1

# L1 = [3, [4, 5, 6, [1, [2, 3]]]]
# print(L1[1][3][1])

# front=0
# rear=len(2)-1
# rear=-1
# print("rear")

# def Enqueue(value):
#     global rear, size, queue
#     if size == len(queue):
#         return False
#     rear += 1
#     size += 1
#     queue[rear] = value
#     return True
# def dequeue(value)

# queue = [4] * 10
# rear = 1
# size = 8
# def Enqueue(value):
#     global rear, size, queue
#     if size == len(queue):
#         return "Queue Overflow"
#     rear += 1
#     queue[rear] = value
#     size += 1
# print(queue)
# print(rear)
# print(size)

# class CircularQueue:
#     def __init__(self, k):
#         self.queue = [0] * k
#         self.size = k
#         self.front = -1
#         self.rear = -1
#     def isFull(self):
#         return (self.rear + 1) % self.size == self.front
#     def isEmpty(self):
#         return self.front == -1
#     def enqueue(self, value):
#         if self.isFull():
#             return False
#         if self.isEmpty():
#             self.front = 0
#         self.rear = (self.rear + 1) % self.size
#         self.queue[self.rear] = value
#         return True
#     def dequeue(self):
#         if self.isEmpty():
#             return False
#         value = self.queue[self.front]
#         if self.front == self.rear:
#             self.front = self.rear = -1
#         else:
#             self.front = (self.front + 1) % self.size
#         return value
#     def peek(self):
#         if self.isEmpty():
#             return None
#         return self.queue[self.front]   

# class MyCircularQueue:

#     def __init__(self, k: int):
#         self.queue = [0] * k
#         self.size = k
#         self.front = -1
#         self.rear = -1

#     def enQueue(self, value: int) -> bool:
#         if self.isFull():
#             return False

#         if self.isEmpty():
#             self.front = 0

#         self.rear = (self.rear + 1) % self.size
#         self.queue[self.rear] = value
#         return True

#     def deQueue(self) -> bool:
#         if self.isEmpty():
#             return False

#         if self.front == self.rear:
#             self.front = self.rear = -1
#         else:
#             self.front = (self.front + 1) % self.size

#         return True

#     def Front(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.front]

#     def Rear(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.rear]

#     def isEmpty(self) -> bool:
#         return self.front == -1

#     def isFull(self) -> bool:
#         return (self.rear + 1) % self.size == self.front

# class MyCircularQueue:
#     def __init__(self, k: int):
#         self.queue = [0] * k
#         self.k = k
#         self.front = 0
#         self.rear = -1
#         self.size = 0
#     def enQueue(self, value: int) -> bool:
#         if self.isFull():
#             return False
#         self.rear = (self.rear + 1) % self.k
#         self.queue[self.rear] = value
#         self.size += 1
#         return True
#     def deQueue(self) -> bool:
#         if self.isEmpty():
#             return False
#         self.front = (self.front + 1) % self.k
#         self.size -= 1
#         return True
#     def Front(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.front]
#     def Rear(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.rear]
#     def isEmpty(self) -> bool:
#         return self.size == 0
#     def isFull(self) -> bool:
#         return self.size == self.k

# class MyCircularQueue:
#     def __init__(self, k: int):
#         self.queue = [0] * k
#         self.k = k
#         self.front = 0
#         self.rear = -1
#         self.size = 0
#     def enQueue(self, value: int) -> bool:
#         if self.isFull():
#             return False
#         self.rear = (self.rear + 1) % self.k
#         self.queue[self.rear] = value
#         self.size += 1
#         return True
#     def deQueue(self) -> bool:
#         if self.isEmpty():
#             return False
#         self.front = (self.front + 1) % self.k
#         self.size -= 1
#         return True
#     def Front(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.front]
#     def Rear(self) -> int:
#         if self.isEmpty():
#             return -1
#         return self.queue[self.rear]
#     def isEmpty(self) -> bool:
#         return self.size == 0
#     def isFull(self) -> bool:
#         return self.size == self.k
# q = MyCircularQueue(3)
# print(q.enQueue(10))  
# print(q.enQueue(20)) 
# print(q.enQueue(30))  
# print(q.enQueue(40))  
# print(q.Rear())       
# print(q.isFull())     
# print(q.deQueue())    
# print(q.enQueue(40)) 
# print(q.Rear())      
# print(q.Front())     

# class MyLinkedList:
#     def __init__(self):
#     def get(self, index: int) -> int:
#     def addAtHead(self, val: int) -> None:
#     def addAtTail(self, val: int) -> None:
#     def addAtIndex(self, index: int, val: int) -> None:
#     def deleteAtIndex(self, index: int) -> None:
        
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# Node1=Node(10)
# Node2=Node(20)
# Node1.data=30
# Node1.next=Node2
# Node1.next=None
# print(Node1.next)

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# Node1 = Node(10)
# Node2 = Node(20)
# Node3 = Node(30)
# Node1.next = Node2
# Node2.next = Node3
# print(Node1.next.data)
# print(Node2.data)
# print(Node3.data)

# l1=[4,5,3,7,6]
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# def createList(l1):
#     head=None
#     temp=head
#     for i in l1:
#         newNode=Node(i)
#     if head is None:
#         head=newNode
#         temp=head
#         return
#     if temp.next:
#         temp=temp.next
#     temp.next=newNode
# createList(l1)

# l1 = [4, 5, 3, 7, 6]
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# def createList(l1):
#     head = None
#     temp = None
#     for i in l1:
#         newNode = Node(i)
#         if head is None:
#             head = newNode
#             temp = newNode
#         else:
#             temp.next = newNode
#             temp = newNode
#     return head
# head = createList(l1)
# current = head
# while current:
#     print(current.data, end=" -> ")
#     current = current.next
# print("None")
      
