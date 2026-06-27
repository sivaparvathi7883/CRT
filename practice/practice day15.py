# Day 15: 50 Coding Problems on Hashing, Sets, Frequency Maps & BSTs
# A massive collection of top LeetCode patterns that reduce O(N^2) time complexities down to O(N) or O(N log N) using Hash Maps, Sets, and BST logic.

# from collections import Counter, defaultdict
# import collections

# class TargetTreeNode:
#     def __init__(self, value=0, left_child=None, right_child=None):
#         self.val = value
#         self.left = left_child
#         self.right = right_child



# def find_two_sum_pairs(numerical_series, target_sum):
#     visited_elements_map = {}
#     for active_idx, current_num in enumerate(numerical_series):
#         required_complement = target_sum - current_num
#         if required_complement in visited_elements_map:
#             return [visited_elements_map[required_complement], active_idx]
#         visited_elements_map[current_num] = active_idx
#     return []

# def check_contains_duplicate(numerical_series):
#     return len(set(numerical_series)) != len(numerical_series)

# def verify_valid_anagram(source_text, target_text):
#     return Counter(source_text) == Counter(target_text)

# def group_isolated_anagrams(words_list):
#     anagram_groups = defaultdict(list)
#     for individual_word in words_list:
#         character_signature = tuple(sorted(individual_word))
#         anagram_groups[character_signature].append(individual_word)
#     return list(anagram_groups.values())

# def extract_top_k_frequent(numerical_series, frequency_cutoff):
#     return [item for item, tally in Counter(numerical_series).most_common(frequency_cutoff)]

# def compute_longest_consecutive_sequence(numerical_series):
#     unique_numbers_pool = set(numerical_series)
#     longest_streak_length = 0
#     for current_num in unique_numbers_pool:
#         if (current_num - 1) not in unique_numbers_pool:
#             current_streak_length = 1
#             while (current_num + current_streak_length) in unique_numbers_pool:
#                 current_streak_length += 1
#             longest_streak_length = max(longest_streak_length, current_streak_length)
#     return longest_streak_length

# def compute_array_intersection_unique(series_alpha, series_beta):
#     return list(set(series_alpha) & set(series_beta))

# def compute_array_intersection_retained(series_alpha, series_beta):
#     frequency_tracker = Counter(series_alpha)
#     intersection_result = []
#     for current_num in series_beta:
#         if frequency_tracker[current_num] > 0:
#             intersection_result.append(current_num)
#             frequency_tracker[current_num] -= 1
#     return intersection_result

# def search_first_unique_character(input_string):
#     character_frequencies = Counter(input_string)
#     for active_idx, current_char in enumerate(input_string):
#         if character_frequencies[current_char] == 1:
#             return active_idx
#     return -1

# def verify_ransom_note_construction(ransom_note, magazine_content):
#     available_characters = Counter(magazine_content)
#     for current_char in ransom_note:
#         if available_characters[current_char] == 0:
#             return False
#         available_characters[current_char] -= 1
#     return True

# def count_jewels_in_stones(jewel_identifiers, stone_collection):
#     verified_jewels_set = set(jewel_identifiers)
#     return sum(1 for individual_stone in stone_collection if individual_stone in verified_jewels_set)

# def extract_disappeared_numbers(numerical_series):
#     present_numbers_set = set(numerical_series)
#     max_limit = len(numerical_series) + 1
#     return [missing_candidate for missing_candidate in range(1, max_limit) if missing_candidate not in present_numbers_set]

# def extract_majority_element(numerical_series):
#     return Counter(numerical_series).most_common(1)[0][0]

# def search_single_isolated_number(numerical_series):
#     element_frequencies = Counter(numerical_series)
#     for individual_num, frequency_tally in element_frequencies.items():
#         if frequency_tally == 1:
#             return individual_num
#     return None

# def verify_isomorphic_strings(string_alpha, string_beta):
#     if len(string_alpha) != len(string_beta):
#         return False
#     forward_mapping, backward_mapping = {}, {}
#     for char_alpha, char_beta in zip(string_alpha, string_beta):
#         if (char_alpha in forward_mapping and forward_mapping[char_alpha] != char_beta) or \
#            (char_beta in backward_mapping and backward_mapping[char_beta] != char_alpha):
#             return False
#         forward_mapping[char_alpha] = char_beta
#         backward_mapping[char_beta] = char_alpha
#     return True

# def verify_word_pattern(structural_pattern, input_sentence):
#     tokenized_words = input_sentence.split()
#     if len(structural_pattern) != len(tokenized_words):
#         return False
#     character_to_word, word_to_character = {}, {}
#     for structural_char, active_word in zip(structural_pattern, tokenized_words):
#         if (structural_char in character_to_word and character_to_word[structural_char] != active_word) or \
#            (active_word in word_to_character and word_to_character[active_word] != structural_char):
#             return False
#         character_to_word[structural_char] = active_word
#         word_to_character[active_word] = structural_char
#     return True

# def calculate_subarray_sum_equals_k(numerical_series, target_sum_k):
#     total_subarrays_count = 0
#     running_prefix_sum = 0
#     prefix_sums_registry = defaultdict(int)
#     prefix_sums_registry[0] = 1
#     for current_num in numerical_series:
#         running_prefix_sum += current_num
#         required_prefix = running_prefix_sum - target_sum_k
#         total_subarrays_count += prefix_sums_registry[required_prefix]
#         prefix_sums_registry[running_prefix_sum] += 1
#     return total_subarrays_count

# def find_max_length_equal_binary_subarray(binary_series):
#     maximum_span_length = 0
#     running_balance_count = 0
#     balance_first_seen_indices = {0: -1}
#     for active_idx, current_bit in enumerate(binary_series):
#         running_balance_count += 1 if current_bit == 1 else -1
#         if running_balance_count in balance_first_seen_indices:
#             current_span_length = active_idx - balance_first_seen_indices[running_balance_count]
#             maximum_span_length = max(maximum_span_length, current_span_length)
#         else:
#             balance_first_seen_indices[running_balance_count] = active_idx
#     return maximum_span_length

# def identify_added_difference_character(string_alpha, string_beta):
#     source_character_frequencies = Counter(string_alpha)
#     for active_char in string_beta:
#         if source_character_frequencies[active_char] == 0:
#             return active_char
#         source_character_frequencies[active_char] -= 1
#     return ""

# def sort_characters_by_frequency(input_string):
#     character_frequencies = Counter(input_string)
#     ordered_segments = [char * tally for char, tally in character_frequencies.most_common()]
#     return "".join(ordered_segments)






# def calculate_minimum_absolute_difference_bst(root_node):
#     sorted_node_values = []
#     def execute_inorder_traversal(current_node):
#         if not current_node:
#             return
#         execute_inorder_traversal(current_node.left)
#         sorted_node_values.append(current_node.val)
#         execute_inorder_traversal(current_node.right)
#     execute_inorder_traversal(root_node)
#     return min(sorted_node_values[idx] - sorted_node_values[idx-1] for idx in range(1, len(sorted_node_values)))

# def isolate_modes_in_bst(root_node):
#     value_frequencies = defaultdict(int)
#     def execute_inorder_traversal(current_node):
#         if not current_node:
#             return
#         execute_inorder_traversal(current_node.left)
#         value_frequencies[current_node.val] += 1
#         execute_inorder_traversal(current_node.right)
#     execute_inorder_traversal(root_node)
#     peak_frequency = max(value_frequencies.values())
#     return [node_val for node_val, frequency in value_frequencies.items() if frequency == peak_frequency]

# def find_two_sum_target_bst(root_node, target_sum):
#     discovered_values_set = set()
#     def execute_dfs_evaluation(current_node):
#         if not current_node:
#             return False
#         if (target_sum - current_node.val) in discovered_values_set:
#             return True
#         discovered_values_set.add(current_node.val)
#         return execute_dfs_evaluation(current_node.left) or execute_dfs_evaluation(current_node.right)
#     return execute_dfs_evaluation(root_node)

# def fetch_kth_smallest_element_bst(root_node, rank_k):
#     traversal_stack = []
#     current_explorer = root_node
#     while True:
#         while current_explorer:
#             traversal_stack.append(current_explorer)
#             current_explorer = current_explorer.left
#         current_explorer = traversal_stack.pop()
#         rank_k -= 1
#         if rank_k == 0:
#             return current_explorer.val
#         current_explorer = current_explorer.right

# def locate_bst_lowest_common_ancestor(root_node, node_p, node_q):
#     current_evaluation_node = root_node
#     while current_evaluation_node:
#         if node_p.val < current_evaluation_node.val and node_q.val < current_evaluation_node.val:
#             current_evaluation_node = current_evaluation_node.left
#         elif node_p.val > current_evaluation_node.val and node_q.val > current_evaluation_node.val:
#             current_evaluation_node = current_evaluation_node.right
#         else:
#             return current_evaluation_node
#     return None

# def validate_bst_integrity(root_node):
#     def enforce_strict_range(current_node, floor_boundary=float('-inf'), ceiling_boundary=float('inf')):
#         if not current_node:
#             return True
#         if current_node.val <= floor_boundary or current_node.val >= ceiling_boundary:
#             return False
#         return enforce_strict_range(current_node.left, floor_boundary, current_node.val) and \
#                enforce_strict_range(current_node.right, current_node.val, ceiling_boundary)
#     return enforce_strict_range(root_node)

# def insert_value_into_bst(root_node, target_value):
#     if not root_node:
#         return TargetTreeNode(target_value)
#     if target_value < root_node.val:
#         root_node.left = insert_value_into_bst(root_node.left, target_value)
#     else:
#         root_node.right = insert_value_into_bst(root_node.right, target_value)
#     return root_node

# def delete_node_from_bst(root_node, deletion_key):
#     if not root_node:
#         return None
#     if deletion_key < root_node.val:
#         root_node.left = delete_node_from_bst(root_node.left, deletion_key)
#     elif deletion_key > root_node.val:
#         root_node.right = delete_node_from_bst(root_node.right, deletion_key)
#     else:
#         if not root_node.left:
#             return root_node.right
#         if not root_node.right:
#             return root_node.left
#         minimum_successor = root_node.right
#         while minimum_successor.left:
#             minimum_successor = minimum_successor.left
#         root_node.val = minimum_successor.val
#         root_node.right = delete_node_from_bst(root_node.right, root_node.val)
#     return root_node

# def convert_sorted_array_to_bst(ordered_nums):
#     if not ordered_nums:
#         return None
#     midpoint_idx = len(ordered_nums) // 2
#     allocated_root = TargetTreeNode(ordered_nums[midpoint_idx])
#     allocated_root.left = convert_sorted_array_to_bst(ordered_nums[:midpoint_idx])
#     allocated_root.right = convert_sorted_array_to_bst(ordered_nums[midpoint_idx+1:])
#     return allocated_root

# def trim_bst_boundaries(root_node, floor_bound, ceiling_bound):
#     if not root_node:
#         return None
#     if root_node.val < floor_bound:
#         return trim_bst_boundaries(root_node.right, floor_bound, ceiling_bound)
#     if root_node.val > ceiling_bound:
#         return trim_bst_boundaries(root_node.left, floor_bound, ceiling_bound)
#     root_node.left = trim_bst_boundaries(root_node.left, floor_bound, ceiling_bound)
#     root_node.right = trim_bst_boundaries(root_node.right, floor_bound, ceiling_bound)
#     return root_node

# def compute_range_sum_bst(root_node, floor_bound, ceiling_bound):
#     if not root_node:
#         return 0
#     if root_node.val < floor_bound:
#         return compute_range_sum_bst(root_node.right, floor_bound, ceiling_bound)
#     if root_node.val > ceiling_bound:
#         return compute_range_sum_bst(root_node.left, floor_bound, ceiling_bound)
#     return root_node.val + compute_range_sum_bst(root_node.left, floor_bound, ceiling_bound) + \
#                           compute_range_sum_bst(root_node.right, floor_bound, ceiling_bound)



# class DirectArrayHashMap:
#     def __init__(self):
#         self._internal_storage = [-1] * 1000001
        
#     def put(self, unique_key: int, assign_value: int) -> None:
#         self._internal_storage[unique_key] = assign_value
        
#     def get(self, unique_key: int) -> int:
#         return self._internal_storage[unique_key]
        
#     def remove(self, unique_key: int) -> None:
#         self._internal_storage[unique_key] = -1


# class DirectArrayHashSet:
#     def __init__(self):
#         self._internal_presence_flags = [False] * 1000001
        
#     def add(self, unique_key: int) -> None:
#         self._internal_presence_flags[unique_key] = True
        
#     def contains(self, unique_key: int) -> bool:
#         return self._internal_presence_flags[unique_key]
        
#     def remove(self, unique_key: int) -> None:
#         self._internal_presence_flags[unique_key] = False



# def check_contains_nearby_duplicate(numerical_series, proximity_limit):
#     last_seen_indices_map = {}
#     for active_idx, current_num in enumerate(numerical_series):
#         if current_num in last_seen_indices_map and (active_idx - last_seen_indices_map[current_num]) <= proximity_limit:
#             return True
#         last_seen_indices_map[current_num] = active_idx
#     return False



# def discover_all_duplicates_in_place(numerical_series):
#     duplicate_elements = []
#     for current_num in numerical_series:
#         target_lookup_index = abs(current_num) - 1
#         if numerical_series[target_lookup_index] < 0:
#             duplicate_elements.append(abs(current_num))
#         else:
#             numerical_series[target_lookup_index] *= -1
#     return duplicate_elements



# def find_universal_word_subsets(words_superset, query_subsets):
#     max_requirements_profile = Counter()
#     for individual_query in query_subsets:
#         for individual_char, frequency_count in Counter(individual_query).items():
#             max_requirements_profile[individual_char] = max(max_requirements_profile[individual_char], frequency_count)



#     universal_matches = []
#     for individual_word in words_superset:
#         word_character_frequencies = Counter(individual_word)
#         if all(word_character_frequencies[char] >= count for char, count in max_requirements_profile.items()):
#             universal_matches.append(individual_word)
#     return universal_matches



# def sum_of_unique_elements(numerical_series):
#     element_frequencies = Counter(numerical_series)
#     return sum(node_val for node_val, frequency in element_frequencies.items() if frequency == 1)



# def identify_destination_city(travel_paths):
#     origin_cities_set = {individual_path[0] for individual_path in travel_paths}
#     for individual_path in travel_paths:
#         destination_candidate = individual_path[1]
#         if destination_candidate not in origin_cities_set:
#             return destination_candidate
#     return ""



# def calculate_missing_number(numerical_series):
#     expected_full_range_sum = sum(range(len(numerical_series) + 1))
#     actual_array_sum = sum(numerical_series)
#     return expected_full_range_sum - actual_array_sum



# def isolate_largest_unique_number(numerical_series):
#     element_frequencies = Counter(numerical_series)
#     unique_elements = [node_val for node_val, frequency in element_frequencies.items() if frequency == 1]
#     return max(unique_elements) if unique_elements else -1



# def verify_valid_sudoku_grid(sudoku_board):
#     registered_placements_set = set()
#     for row_idx in range(9):
#         for col_idx in range(9):
#             grid_value = sudoku_board[row_idx][col_idx]
#             if grid_value != '.':
#                 row_signature = (row_idx, grid_value)
#                 column_signature = (grid_value, col_idx)
#                 block_signature = (row_idx // 3, col_idx // 3, grid_value)
#                 if row_signature in registered_placements_set or \
#                    column_signature in registered_placements_set or \
#                    block_signature in registered_placements_set:
#                     return False
#                 registered_placements_set.add(row_signature)
#                 registered_placements_set.add(column_signature)
#                 registered_placements_set.add(block_signature)
#     return True



# def verify_array_pairs_divisible(numerical_series, divisor_k):
#     remainder_frequencies = [0] * divisor_k
#     for current_num in numerical_series:
#         remainder_frequencies[current_num % divisor_k] += 1
#     if remainder_frequencies[0] % 2 != 0:
#         return False
#     for current_remainder in range(1, divisor_k // 2 + 1):
#         complement_remainder = divisor_k - current_remainder
#         if remainder_frequencies[current_remainder] != remainder_frequencies[complement_remainder]:
#             return False
#     return True



# def minimize_unique_integers_after_removals(numerical_series, elimination_allowance):
#     sorted_frequency_counts = sorted(Counter(numerical_series).values())
#     total_remaining_uniques = len(sorted_frequency_counts)
#     for operational_frequency in sorted_frequency_counts:
#         if elimination_allowance >= operational_frequency:
#             elimination_allowance -= operational_frequency
#             total_remaining_uniques -= 1
#         else:
#             break
#     return total_remaining_uniques



# def discover_first_missing_positive(numerical_series):
#     unique_elements_pool = set(numerical_series)
#     missing_candidate_pointer = 1
#     while missing_candidate_pointer in unique_elements_pool:
#         missing_candidate_pointer += 1
#     return missing_candidate_pointer



# def track_players_performance(match_records):
#     loss_registry = defaultdict(int)
#     for winner_player, loser_player in match_records:
#         if winner_player not in loss_registry:
#             loss_registry[winner_player] = 0
#         loss_registry[loser_player] += 1
#     undefeated_players = sorted([player for player, loss_count in loss_registry.items() if loss_count == 0])
#     single_loss_players = sorted([player for player, loss_count in loss_registry.items() if loss_count == 1])
#     return [undefeated_players, single_loss_players]



# def determine_if_strings_are_close(word_alpha, word_beta):
#     if set(word_alpha) != set(word_beta):
#         return False
#     return sorted(Counter(word_alpha).values()) == sorted(Counter(word_beta).values())



# def calculate_minimum_steps_for_anagram(source_text, target_text):
#     source_character_frequencies = Counter(source_text)
#     for evaluation_char in target_text:
#         if source_character_frequencies[evaluation_char] > 0:
#             source_character_frequencies[evaluation_char] -= 1
#     return sum(source_character_frequencies.values())



# def compute_prefix_common_array(series_alpha, series_beta):
#     historically_discovered_elements = set()
#     prefix_common_history = []
#     current_shared_count = 0
#     for element_alpha, element_beta in zip(series_alpha, series_beta):
#         if element_alpha in historically_discovered_elements:
#             current_shared_count += 1
#         historically_discovered_elements.add(element_alpha)
#         if element_beta in historically_discovered_elements:
#             current_shared_count += 1
#         historically_discovered_elements.add(element_beta)
#         prefix_common_history.append(current_shared_count)
#     return prefix_common_history


# def count_identical_good_pairs(numerical_series):
#     element_frequencies = Counter(numerical_series)
#     return sum(frequency * (frequency - 1) // 2 for frequency in element_frequencies.values())


# def verify_happy_number(evaluation_target):
#     previously_encountered_values = set()
#     while evaluation_target != 1 and evaluation_target not in previously_encountered_values:
#         previously_encountered_values.add(evaluation_target)
#         evaluation_target = sum(int(digit_char)**2 for digit_char in str(evaluation_target))
#     return evaluation_target == 1