# # Day 5 Practice Problems: List Methods and Problem Solving

# def problem_1_list_append():
#     nums = []
#     nums.append(100)
#     nums.append(200)
#     print(nums)


# def problem_2_list_extend():
#     lst1 = [10, 20]
#     lst2 = [30, 40]
#     lst1.extend(lst2)
#     print(lst1)


# def problem_3_list_insert():
#     fruits = ["kiwi", "mango"]
#     fruits.insert(1, "pineapple")
#     print(fruits)


# def problem_4_list_remove():
#     items = [7, 3, 7, 8]
#     items.remove(7)
#     print(items)


# def problem_5_list_pop():
#     nums = [100, 200, 300]
#     last = nums.pop()
#     print(last, nums)


# def problem_6_list_index():
#     animals = ["dog", "cat", "bird"]
#     print(animals.index("bird"))


# def problem_7_list_count():
#     nums = [9, 3, 9, 9, 4]
#     print(nums.count(9))


# def problem_8_list_sort():
#     nums = [5, 2, 9, 1]
#     nums.sort()
#     print(nums)


# def problem_9_list_reverse():
#     nums = [9, 8, 7]
#     nums.reverse()
#     print(nums)


# def problem_10_map_input():
#     raw = "4 5 6" 
#     nums = list(map(int, raw.split()))
#     print(nums)


# def problem_11_sum_list():
#     nums = [40, 50, 60]
#     total = 0
#     for n in nums: 
#         total += n
#     print(total)


# def problem_12_product_list():
#     nums = [5, 6, 2]
#     prod = 1
#     for n in nums: 
#         prod *= n
#     print(prod)


# def problem_13_sum_of_squares():
#     nums = [2, 3, 4]
#     total = 0
#     for n in nums: 
#         total += (n ** 2)
#     print(total)


# def problem_14_frequency_count():
#     nums = [4, 4, 5, 6, 6, 6]
#     freq = {}
#     for n in nums:
#         freq[n] = freq.get(n, 0) + 1
#     print(freq)


# def problem_15_all_pairs():
#     nums = [4, 5, 6]
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             print((nums[i], nums[j]))


# def problem_16_list_clear():
#     lst = [7, 8, 9]
#     lst.clear()
#     print(lst)


# def problem_17_min_max_loops():
#     nums = [12, 45, 23, 8]
#     current_max = nums[0]
#     for n in nums:
#         if n > current_max: 
#             current_max = n
#     print(current_max)


# def problem_18_copy_list():
#     lst1 = [4, 5, 6]
#     lst2 = lst1.copy() 
#     lst2.append(7)
#     print(lst1, lst2)


# def problem_19_filter_evens():
#     nums = [10, 11, 12, 13, 14]
#     evens = []
#     for n in nums:
#         if n % 2 == 0: 
#             evens.append(n)
#     print(evens)


# def problem_20_list_membership():
#     nums = [25, 50, 75]
#     print(50 in nums)


# if __name__ == "__main__":
#     print("Welcome to Day 5 Practice Problems (Alternative Examples)!")
#     print("hello")
    
   