# # Day 6 Practice Problems: Searching Algorithms and Big O


# def problem_1_linear_search_basic():
#     def linear_search(items, target_val):
#         for idx in range(len(items)):
#             if items[idx] == target_val:
#                 return idx
#         return -1
    
#     sample_arr = [42, 7, 19, 88, 3]
#     print(linear_search(sample_arr, 88))


# def problem_2_linear_search_count():
#     def count_occurrences(items, target_val):
#         match_count = 0
#         for element in items:
#             if element == target_val:
#                 match_count += 1
#         return match_count
    
#     sample_arr = [1, 3, 7, 3, 3, 9, 3]
#     print(count_occurrences(sample_arr, 3))


# def problem_3_linear_search_all_indices():
#     def find_all_indices(items, target_val):
#         collected_indices = []
#         for idx, element in enumerate(items):
#             if element == target_val:
#                 collected_indices.append(idx)
#         return collected_indices
    
#     sample_arr = [5, 12, 5, 7, 5, 9]
#     print(find_all_indices(sample_arr, 5))


# def problem_4_binary_search_basic():
#     def binary_search(sorted_items, target_val):
#         low, high = 0, len(sorted_items) - 1
#         while low <= high:
#             middle = (low + high) // 2
#             if sorted_items[middle] == target_val:
#                 return middle
#             elif sorted_items[middle] < target_val:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return -1
    
#     sorted_arr = [2, 4, 6, 8, 10, 12, 14]
#     print(binary_search(sorted_arr, 10))


# def problem_5_binary_search_recursive():
#     def binary_search_rec(sorted_items, target_val, low, high):
#         if low > high:
#             return -1
#         middle = (low + high) // 2
#         if sorted_items[middle] == target_val:
#             return middle
#         elif sorted_items[middle] < target_val:
#             return binary_search_rec(sorted_items, target_val, middle + 1, high)
#         else:
#             return binary_search_rec(sorted_items, target_val, low, middle - 1)
            
#     sorted_arr = [10, 20, 30, 40, 50]
#     print(binary_search_rec(sorted_arr, 40, 0, len(sorted_arr) - 1))


# def problem_6_find_first_occurrence():
#     def first_occurrence(sorted_items, target_val):
#         low, high = 0, len(sorted_items) - 1
#         saved_index = -1
#         while low <= high:
#             middle = (low + high) // 2
#             if sorted_items[middle] == target_val:
#                 saved_index = middle
#                 high = middle - 1  
#             elif sorted_items[middle] < target_val:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return saved_index
        
#     duplicated_sorted = [1, 2, 2, 2, 3, 4, 5]
#     print(first_occurrence(duplicated_sorted, 2))


# def problem_7_find_last_occurrence():
#     def last_occurrence(sorted_items, target_val):
#         low, high = 0, len(sorted_items) - 1
#         saved_index = -1
#         while low <= high:
#             middle = (low + high) // 2
#             if sorted_items[middle] == target_val:
#                 saved_index = middle
#                 low = middle + 1  
#             elif sorted_items[middle] < target_val:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return saved_index
        
#     duplicated_sorted = [1, 2, 2, 2, 3, 4, 5]
#     print(last_occurrence(duplicated_sorted, 2))


# def problem_8_is_sorted():
#     def verify_ascending(items):
#         for idx in range(1, len(items)):
#             if items[idx] < items[idx - 1]:
#                 return False
#         return True
        
#     print(verify_ascending([1, 5, 10, 15]))
#     print(verify_ascending([1, 15, 5, 10]))


# def problem_9_search_insert_position():
#     def search_insert(sorted_items, target_val):
#         low, high = 0, len(sorted_items) - 1
#         while low <= high:
#             middle = (low + high) // 2
#             if sorted_items[middle] == target_val:
#                 return middle
#             elif sorted_items[middle] < target_val:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return low
        
#     sorted_arr = [1, 3, 5, 6]
#     print(search_insert(sorted_arr, 4))


# def problem_10_linear_search_max():
#     def find_maximum(items):
#         if not items:
#             return None
#         highest = items[0]
#         for element in items:
#             if element > highest:
#                 highest = element
#         return highest
        
#     print(find_maximum([23, 54, 12, 98, 32]))


# def problem_11_linear_search_min():
#     def find_minimum(items):
#         if not items:
#             return None
#         lowest = items[0]
#         for element in items:
#             if element < lowest:
#                 lowest = element
#         return lowest
        
#     print(find_minimum([23, 54, 12, 98, 32]))


# def problem_12_count_even_numbers():
#     def count_evens(items):
#         even_count = 0
#         for num in items:
#             if num % 2 == 0:
#                 even_count += 1
#         return even_count
        
#     print(count_evens([1, 2, 3, 4, 5, 6, 7, 8]))


# def problem_13_contains_vowel():
#     def check_for_vowels(input_str):
#         vowel_set = "aeiouAEIOU"
#         for character in input_str:
#             if character in vowel_set:
#                 return True
#         return False
        
#     print(check_for_vowels("Rhythm"))
#     print(check_for_vowels("Python"))


# def problem_14_find_prefix():
#     def strings_with_prefix(items, target_prefix):
#         matches = []
#         for word in items:
#             if word.startswith(target_prefix):
#                 matches.append(word)
#         return matches
        
#     words = ["apple", "apricot", "banana", "avocado"]
#     print(strings_with_prefix(words, "ap"))


# def problem_15_find_peak_linear():
#     def find_first_peak(items):
#         length = len(items)
#         if length == 1:
#             return 0
#         if items[0] >= items[1]:
#             return 0
#         for idx in range(1, length - 1):
#             if items[idx] >= items[idx - 1] and items[idx] >= items[idx + 1]:
#                 return idx
#         if items[length - 1] >= items[length - 2]:
#             return length - 1
#         return -1
        
#     print(find_first_peak([1, 3, 20, 4, 1, 0]))  


# def problem_16_find_boolean_transition():
#     def find_first_true(boolean_items):
#         low, high = 0, len(boolean_items) - 1
#         saved_index = -1
#         while low <= high:
#             middle = (low + high) // 2
#             if boolean_items[middle]:
#                 saved_index = middle
#                 high = middle - 1 
#             else:
#                 low = middle + 1   
#         return saved_index
        
#     print(find_first_true([False, False, False, True, True]))


# def problem_17_search_2d_linear():
#     def search_matrix(grid, target_val):
#         for r_idx in range(len(grid)):
#             for c_idx in range(len(grid[0])):
#                 if grid[r_idx][c_idx] == target_val:
#                     return (r_idx, c_idx)
#         return (-1, -1)
        
#     matrix = [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9]
#     ]
#     print(search_matrix(matrix, 6))


# def problem_18_square_root_binary_search():
#     def integer_square_root(value):
#         if value < 2:
#             return value
#         low, high = 1, value // 2
#         while low <= high:
#             middle = (low + high) // 2
#             square = middle * middle
#             if square == value:
#                 return middle
#             elif square < value:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return high
        
#     print(integer_square_root(15)) 
# HIDDEN_TARGET = 7
# def guess(num):
#     if num == HIDDEN_TARGET:
#         return 0
#     return 1 if num < HIDDEN_TARGET else -1

# def problem_19_guess_number_game():
#     def guess_number(upper_bound):
#         low, high = 1, upper_bound
#         while low <= high:
#             middle = (low + high) // 2
#             api_response = guess(middle)
#             if api_response == 0:
#                 return middle
#             elif api_response == 1:
#                 low = middle + 1
#             else:
#                 high = middle - 1
#         return -1
        
#     print(guess_number(10))


# def problem_20_count_rotations():
#     def find_rotation_count(rotated_items):
#         for idx in range(1, len(rotated_items)):
#             if rotated_items[idx] < rotated_items[idx - 1]:
#                 return idx
#         return 0
#     print(find_rotation_count([8, 10, 2, 4, 6]))



   