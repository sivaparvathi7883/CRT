# # Day 8 Practice Problems: Advanced Sorting & Recursion

# def problem_1_recursion_base_case():
#     def countdown(number):
#         if number < 1:
#             return
#         print(number, end=" ")
#         countdown(number - 1) 
#     print("Countdown from 5:")
#     countdown(5)
#     print()


# def problem_2_recursive_sum_array():
#     def sum_elements(numbers_list):
#         if not numbers_list:
#             return 0
#         return numbers_list[0] + sum_elements(numbers_list[1:])        
#     sample_dataset = [10, 25, 5, 40]
#     print(f"Recursive sum of {sample_dataset}:")
#     print(sum_elements(sample_dataset))


# def problem_3_merge_two_sorted_lists():
#     def merge_sorted_pairs(left_list, right_list):
#         merged_result = []
#         left_ptr = right_ptr = 0        
#         while left_ptr < len(left_list) and right_ptr < len(right_list):
#             if left_list[left_ptr] <= right_list[right_ptr]:
#                 merged_result.append(left_list[left_ptr])
#                 left_ptr += 1
#             else:
#                 merged_result.append(right_list[right_ptr])
#                 right_ptr += 1
#         merged_result.extend(left_list[left_ptr:])
#         merged_result.extend(right_list[right_ptr:])
#         return merged_result
#     group_a = [11, 15, 19]
#     group_b = [12, 14, 20]
#     print(merge_sorted_pairs(group_a, group_b))


# def problem_4_merge_sort_split():
#     def divide_collection(items):
#         midpoint = len(items) // 2
#         left_slice = items[:midpoint]
#         right_slice = items[midpoint:]
#         return left_slice, right_slice
#     dataset = [100, 200, 300, 400, 500]
#     left, right = divide_collection(dataset)
#     print(f"Split results -> Left: {left} | Right: {right}")


# def problem_5_merge_sort_full():
#     def merge(l1, l2):
#         res = []
#         i = j = 0
#         while i < len(l1) and j < len(l2):
#             if l1[i] < l2[j]:
#                 res.append(l1[i])
#                 i += 1
#             else:
#                 res.append(l2[j])
#                 j += 1
#         res.extend(l1[i:])
#         res.extend(l2[j:])
#         return res


#     def merge_sort(collection):
#         if len(collection) <= 1:
#             return collection        
#         mid = len(collection) // 2
#         left_sorted = merge_sort(collection[:mid])
#         right_sorted = merge_sort(collection[mid:])        
#         return merge(left_sorted, right_sorted)
#     unorganized = [45, -3, 12, 90, 0, 22]
#     print(merge_sort(unorganized))


# def problem_6_quick_sort_partition():
#     def split_by_pivot(collection, pivot_value):
#         smaller = [item for item in collection if item < pivot_value]
#         equal = [item for item in collection if item == pivot_value]
#         larger = [item for item in collection if item > pivot_value]
#         return smaller, equal, larger
#     mixed_bag = [15, 3, 22, 15, 7, 85, 12]
#     low, identical, high = split_by_pivot(mixed_bag, 15)
#     print(f"Pivot (15) Split -> Less: {low}, Equal: {identical}, Greater: {high}")


# def problem_7_quick_sort_full():
#     def quick_sort(collection):
#         if len(collection) <= 1:
#             return collection
#         pivot = collection[len(collection) // 2]        
#         less_than = [x for x in collection if x < pivot]
#         equal_to = [x for x in collection if x == pivot]
#         greater_than = [x for x in collection if x > pivot]        
#         return quick_sort(less_than) + equal_to + quick_sort(greater_than)
#     unsorted_data = [9, -2, 105, 43, 8, 0, 43]
#     print(quick_sort(unsorted_data))


# def problem_8_sort_tuples():
#     inventory_items = [("Widgets", 45), ("Gadgets", 12), ("Doodads", 89), ("Gizmos", 4)]
#     by_quantity = sorted(inventory_items, key=lambda record: record[1])
#     print(by_quantity)


# def problem_9_sort_strings_by_length():
#     mammals = ["rhinoceros", "cat", "kangaroo", "ox", "leopard"]
#     sorted_mammals = sorted(mammals, key=len)
#     print(sorted_mammals)


# def problem_10_recursive_string_reverse():
#     def invert_text(text):
#         if not text:
#             return ""
#         return invert_text(text[1:]) + text[0]
#     original = "Recursive"
#     print(f"Reversing '{original}': {invert_text(original)}")


# def problem_11_recursive_power():
#     def compute_power(base_val, exponent):
#         if exponent == 0:
#             return 1
#         return base_val * compute_power(base_val, exponent - 1)
#     print(compute_power(3, 4))  # 3^4 = 81


# def problem_12_quick_sort_descending():
#     def quick_sort_descending(collection):
#         if len(collection) <= 1:
#             return collection
#         pivot = collection[len(collection) // 2]
#         greater_than = [item for item in collection if item > pivot]
#         equal_to = [item for item in collection if item == pivot]
#         less_than = [item for item in collection if item < pivot]        
#         return quick_sort_descending(greater_than) + equal_to + quick_sort_descending(less_than)
#     numerical_series = [5, 13, 2, 8, 64, 1]
#     print(quick_sort_descending(numerical_series))


# def problem_13_check_stability_concept():
#     print("Stability Concept Evaluation:")
#     is_stable_mechanism = True
#     print(f"Does standard grouping preserve tracking relative order? {is_stable_mechanism}")


# def problem_14_merge_three_arrays():
#     def blend(a, b):
#         out = []
#         i = j = 0
#         while i < len(a) and j < len(b):
#             if a[i] <= b[j]:
#                 out.append(a[i]); i += 1
#             else:
#                 out.append(b[j]); j += 1
#         out.extend(a[i:]); out.extend(b[j:])
#         return out


#     def merge_triplet_series(arr1, arr2, arr3):
#         staged_blend = blend(arr1, arr2)
#         return blend(staged_blend, arr3)
#     set1, set2, set3 = [1, 10], [2, 11], [3, 12]
#     print(merge_triplet_series(set1, set2, set3))


# def problem_15_recursive_fib_memoization():
#     lookup_cache = {}    
#     def memoized_fibonacci(steps):
#         if steps in lookup_cache:
#             return lookup_cache[steps]
#         if steps <= 1:
#             return steps           
#         lookup_cache[steps] = memoized_fibonacci(steps - 1) + memoized_fibonacci(steps - 2)
#         return lookup_cache[steps]
#     print(f"Fibonacci at index 12: {memoized_fibonacci(12)}")


# def problem_16_find_median_unsorted():
#     def compute_median(values):
#         ordered = sorted(values)
#         size = len(ordered)
#         midpoint = size // 2
#         if size % 2 == 0:
#             return (ordered[midpoint - 1] + ordered[midpoint]) / 2.0
#         return ordered[midpoint]
#     odd_dataset = [7, 1, 3, 9, 5]          
#     even_dataset = [10, 20, 30, 40, 50, 60] 
#     print(f"Odd length median: {compute_median(odd_dataset)} | Even length median: {compute_median(even_dataset)}")


# def problem_17_sort_ignoring_case():
#     mixed_strings = ["zebra", "Apple", "blueberry", "Cantaloupe"]
#     alphabetical = sorted(mixed_strings, key=lambda term: term.lower())
#     print(alphabetical)


# def problem_18_sort_dictionaries_by_value():
#     game_lobby = [
#         {"player": "CyberKnight", "score": 2500},
#         {"player": "PixelWizard", "score": 9800},
#         {"player": "ShadowNinja", "score": 1200}
#     ]
#     ranked_lobby = sorted(game_lobby, key=lambda entry: entry["score"])
#     print(ranked_lobby)


# def problem_19_in_place_partition():
#     def execute_in_place_partition(sequence, low_idx, high_idx):
#         pivot_val = sequence[high_idx]
#         boundary_ptr = low_idx - 1        
#         for scanner in range(low_idx, high_idx):
#             if sequence[scanner] <= pivot_val:
#                 boundary_ptr += 1
#                 sequence[boundary_ptr], sequence[scanner] = sequence[scanner], sequence[boundary_ptr]            
#         sequence[boundary_ptr + 1], sequence[high_idx] = sequence[high_idx], sequence[boundary_ptr + 1]
#         return boundary_ptr + 1
#     array_to_partition = [4, 12, 7, 3, 9, 8]
#     pivot_location = execute_in_place_partition(array_to_partition, 0, len(array_to_partition) - 1)
#     print(f"Array after partitioning around last element: {array_to_partition} (Pivot index: {pivot_location})")


# def problem_20_in_place_quicksort_full():
#     # Helper referencing the partition mechanism directly
#     def partition(arr, low, high):
#         pivot = arr[high]
#         i = low - 1
#         for j in range(low, high):
#             if arr[j] <= pivot:
#                 i += 1
#                 arr[i], arr[j] = arr[j], arr[i]
#         arr[i + 1], arr[high] = arr[high], arr[i + 1]
#         return i + 1


#     def recursive_in_place_quicksort(arr, low, high):
#         if low < high:
#             partition_boundary = partition(arr, low, high)
#             recursive_in_place_quicksort(arr, low, partition_boundary - 1)
#             recursive_in_place_quicksort(arr, partition_boundary + 1, high)
#     unsorted_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]
#     recursive_in_place_quicksort(unsorted_list, 0, len(unsorted_list) - 1)
#     print(f"Sorted array via in-place Quicksort: {unsorted_list}")


