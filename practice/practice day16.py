# import heapq
# from collections import Counter

# class SinglyListNode:
#     def __init__(self, value=0, next_node=None):
#         self.val = value
#         self.next = next_node


# ## =====================================================================
# ## Core Heap & Priority Queue Patterns
# ## =====================================================================

# def find_kth_largest_element(numerical_array, target_rank):
#     priority_min_heap = []
#     for current_num in numerical_array:
#         heapq.heappush(priority_min_heap, current_num)
#         if len(priority_min_heap) > target_rank:
#             heapq.heappop(priority_min_heap)
#     return priority_min_heap[0]

# def find_top_k_frequent_elements(numerical_array, frequency_cutoff):
#     element_frequencies = Counter(numerical_array)
#     priority_min_heap = []
#     for unique_element, frequency_tally in element_frequencies.items():
#         heapq.heappush(priority_min_heap, (frequency_tally, unique_element))
#         if len(priority_min_heap) > frequency_cutoff:
#             heapq.heappop(priority_min_heap)
#     return [unique_element for frequency_tally, unique_element in priority_min_heap]

# def calculate_last_stone_weight(stone_weights):
#     inverted_max_heap = [-individual_weight for individual_weight in stone_weights]
#     heapq.heapify(inverted_max_heap)
#     while len(inverted_max_heap) > 1:
#         heaviest_stone_one = -heapq.heappop(inverted_max_heap)
#         heaviest_stone_two = -heapq.heappop(inverted_max_heap)
#         if heaviest_stone_one != heaviest_stone_two:
#             residual_weight = heaviest_stone_one - heaviest_stone_two
#             heapq.heappush(inverted_max_heap, -residual_weight)
#     return -inverted_max_heap[0] if inverted_max_heap else 0


# ## =====================================================================
# ## Advanced Stream Processing & Multi-List Merging
# ## =====================================================================

# def merge_k_sorted_linked_lists(linked_list_heads):
#     priority_min_heap = []
#     for list_idx, structural_head in enumerate(linked_list_heads):
#         if structural_head:
#             heapq.heappush(priority_min_heap, (structural_head.val, list_idx, structural_head))
            
#     structural_dummy = SinglyListNode(0)
#     current_builder = structural_dummy
#     while priority_min_heap:
#         extracted_val, list_idx, active_node = heapq.heappop(priority_min_heap)
#         current_builder.next = active_node
#         current_builder = current_builder.next
#         if active_node.next:
#             heapq.heappush(priority_min_heap, (active_node.next.val, list_idx, active_node.next))
            
#     return structural_dummy.next

# def construct_linked_list_from_array(numerical_sequence):
#     structural_dummy = SinglyListNode(0)
#     current_builder = structural_dummy
#     for node_val in numerical_sequence:
#         current_builder.next = SinglyListNode(node_val)
#         current_builder = current_builder.next
#     return structural_dummy.next

# def serialize_linked_list_to_string(structural_head):
#     serialized_elements = []
#     current_node = structural_head
#     while current_node:
#         serialized_elements.append(str(current_node.val))
#         current_node = current_node.next
#     return " -> ".join(serialized_elements)


# class DataStreamMedianFinder:
#     def __init__(self):
#         self.lower_half_max_heap = []
#         self.upper_half_min_heap = []

#     def add_number(self, target_num: int) -> None:
#         heapq.heappush(self.lower_half_max_heap, -target_num)
#         if self.lower_half_max_heap and self.upper_half_min_heap and (-self.lower_half_max_heap[0] > self.upper_half_min_heap[0]):
#             displaced_value = -heapq.heappop(self.lower_half_max_heap)
#             heapq.heappush(self.upper_half_min_heap, displaced_value)
            
#         if len(self.lower_half_max_heap) > len(self.upper_half_min_heap) + 1:
#             displaced_value = -heapq.heappop(self.lower_half_max_heap)
#             heapq.heappush(self.upper_half_min_heap, displaced_value)
#         elif len(self.upper_half_min_heap) > len(self.lower_half_max_heap):
#             displaced_value = heapq.heappop(self.upper_half_min_heap)
#             heapq.heappush(self.lower_half_max_heap, -displaced_value)

#     def calculate_stream_median(self) -> float:
#         if len(self.lower_half_max_heap) > len(self.upper_half_min_heap):
#             return float(-self.lower_half_max_heap[0])
#         return (-self.lower_half_max_heap[0] + self.upper_half_min_heap[0]) / 2.0