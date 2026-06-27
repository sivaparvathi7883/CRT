# # Day 7 Practice Problems: Space Complexity & Sorting Algorithms

# def problem_1_find_max():
#     def get_maximum(sequence):
#         if not sequence:
#             return None
#         highest_val = sequence[0]
#         for element in sequence:
#             if element > highest_val:
#                 highest_val = element
#         return highest_val
#     dataset = [14, 5, 29, 7, 18]
#     print(get_maximum(dataset))


# def problem_2_find_min():
#     def get_minimum(sequence):
#         if not sequence:
#             return None
#         lowest_val = sequence[0]
#         for element in sequence:
#             if element < lowest_val:
#                 lowest_val = element
#         return lowest_val
#     dataset = [14, 5, 29, 7, 18]
#     print(get_minimum(dataset))


# def problem_3_find_second_max():
#     def second_largest(numbers):
#         top_one = top_two = float('-inf')
#         for item in numbers:
#             if item > top_one:
#                 top_two = top_one
#                 top_one = item
#             elif item > top_two and item != top_one:
#                 top_two = item
#         return top_two
#     dataset = [12, 35, 1, 10, 34, 1]
#     print(second_largest(dataset))


# def problem_4_find_second_min():
#     def second_smallest(numbers):
#         bottom_one = bottom_two = float('inf')
#         for item in numbers:
#             if item < bottom_one:
#                 bottom_two = bottom_one
#                 bottom_one = item
#             elif item < bottom_two and item != bottom_one:
#                 bottom_two = item
#         return bottom_two
#     dataset = [12, 35, 1, 10, 34, 2]
#     print(second_smallest(dataset))


# def problem_5_print_even_indices():
#     def display_even_positions(collection):
#         for idx in range(0, len(collection), 2):
#             print(collection[idx], end=" ")
#         print()
#     display_even_positions([10, 20, 30, 40, 50, 60, 70])


# def problem_6_print_odd_indices():
#     def display_odd_positions(collection):
#         for idx in range(1, len(collection), 2):
#             print(collection[idx], end=" ")
#         print()
#     display_odd_positions([10, 20, 30, 40, 50, 60, 70])


# def problem_7_find_even_index_max():
#     def max_at_evens(collection):
#         if not collection:
#             return None
#         peak_val = collection[0]
#         for idx in range(0, len(collection), 2):
#             if collection[idx] > peak_val:
#                 peak_val = collection[idx]
#         return peak_val
#     print(max_at_evens([5, 100, 25, 200, 15, 50]))  # Evaluates indices 0, 2, 4 -> max is 25


# def problem_8_find_odd_index_max():
#     def max_at_odds(collection):
#         if len(collection) < 2:
#             return None
#         peak_val = collection[1]
#         for idx in range(1, len(collection), 2):
#             if collection[idx] > peak_val:
#                 peak_val = collection[idx]
#         return peak_val
#     print(max_at_odds([5, 100, 25, 200, 15, 50]))  # Evaluates indices 1, 3, 5 -> max is 200


# def problem_9_print_square_indices():
#     def perfect_square_steps(collection):
#         step = 0
#         while step * step < len(collection):
#             print(collection[step * step], end=" ")
#             step += 1
#         print()
#     perfect_square_steps(["a", "b", "c", "d", "e", "f", "g"])  # Prints index 0, 1, 4


# def problem_10_print_cube_indices():
#     def perfect_cube_steps(collection):
#         step = 0
#         while step * step * step < len(collection):
#             print(collection[step * step * step], end=" ")
#             step += 1
#         print()
#     perfect_cube_steps(list(range(15)))  # Prints index 0, 1, 8


# def problem_11_check_sorted():
#     def verify_order(items):
#         for idx in range(1, len(items)):
#             if items[idx] < items[idx - 1]:
#                 return False
#         return True
#     print(verify_order([3, 7, 9, 12]))
#     print(verify_order([3, 9, 7, 12]))


# def problem_12_bubble_sort_one_pass():
#     def execute_single_bubble_pass(items):
#         for cursor in range(len(items) - 1):
#             if items[cursor] > items[cursor + 1]:
#                 items[cursor], items[cursor + 1] = items[cursor + 1], items[cursor]
#         return items
#     print(execute_single_bubble_pass([25, 14, 33, 2, 8]))


# def problem_13_bubble_sort_full():
#     def bubble_sort(items):
#         length = len(items)
#         for pass_num in range(length):
#             is_swapped = False
#             for cursor in range(0, length - pass_num - 1):
#                 if items[cursor] > items[cursor + 1]:
#                     items[cursor], items[cursor + 1] = items[cursor + 1], items[cursor]
#                     is_swapped = True
#             if not is_swapped:
#                 break
#         return items
#     print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))


# def problem_14_selection_sort_find_min_idx():
#     def locate_min_index_from(items, boundary_start):
#         lowest_position = boundary_start
#         for current in range(boundary_start + 1, len(items)):
#             if items[current] < items[lowest_position]:
#                 lowest_position = current
#         return lowest_position
#     print(locate_min_index_from([9, 8, 4, 6, 7], 2))  # Searches [4, 6, 7], returns index 2


# def problem_15_selection_sort_full():
#     def selection_sort(items):
#         length = len(items)
#         for base_position in range(length):
#             minimum_idx = base_position
#             for scanner in range(base_position + 1, length):
#                 if items[scanner] < items[minimum_idx]:
#                     minimum_idx = scanner
#             items[base_position], items[minimum_idx] = items[minimum_idx], items[base_position]
#         return items
#     print(selection_sort([29, 10, 14, 37, 13]))


# def problem_16_insertion_sort_shift():
#     def inject_and_shift(sorted_list, element_key):
#         sorted_list.append(0)  # Expand size footprint
#         pointer = len(sorted_list) - 2
#         while pointer >= 0 and element_key < sorted_list[pointer]:
#             sorted_list[pointer + 1] = sorted_list[pointer]
#             pointer -= 1
#         sorted_list[pointer + 1] = element_key
#         return sorted_list
#     print(inject_and_shift([10, 20, 30, 40], 25))


# def problem_17_insertion_sort_full():
#     def insertion_sort(items):
#         for index in range(1, len(items)):
#             active_value = items[index]
#             backward_pointer = index - 1
#             while backward_pointer >= 0 and active_value < items[backward_pointer]:
#                 items[backward_pointer + 1] = items[backward_pointer]
#                 backward_pointer -= 1
#             items[backward_pointer + 1] = active_value
#         return items
#     print(insertion_sort([12, 11, 13, 5, 6]))


# def problem_18_sort_descending():
#     def bubble_sort_descending(items):
#         length = len(items)
#         for pass_num in range(length):
#             for cursor in range(0, length - pass_num - 1):
#                 if items[cursor] < items[cursor + 1]:  # Less than sign for descending sorting order
#                     items[cursor], items[cursor + 1] = items[cursor + 1], items[cursor]
#         return items
#     print(bubble_sort_descending([3, 1, 4, 1, 5, 9]))


# def problem_19_find_3_max():
#     def extract_top_three(collection):
#         if len(collection) < 3:
#             return None
#         return sorted(collection, reverse=True)[:3]
#     print(extract_top_three([40, 10, 50, 90, 5, 75]))


# def problem_20_in_place_swap():
#     def swap_positions(collection, index_a, index_b):
#         collection[index_a], collection[index_b] = collection[index_b], collection[index_a]
#         return collection
#     sample_list = ["First", "Second", "Third"]
#     print(swap_positions(sample_list, 0, 2))


    
  