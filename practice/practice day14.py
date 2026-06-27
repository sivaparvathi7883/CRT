# import collections

# class BinaryTreeNode:
#     def __init__(self, value=0, left_node=None, right_node=None):
#         self.val = value
#         self.left = left_node
#         self.right = right_node
# def get_inorder_recursive(root_node):
#     accumulated_vals = []
#     def traverse_depth(current):
#         if not current: 
#             return
#         traverse_depth(current.left)
#         accumulated_vals.append(current.val)
#         traverse_depth(current.right)
#     traverse_depth(root_node)
#     return accumulated_vals


# def get_preorder_recursive(root_node):
#     accumulated_vals = []
#     def traverse_depth(current):
#         if not current: 
#             return
#         accumulated_vals.append(current.val)
#         traverse_depth(current.left)
#         traverse_depth(current.right)
#     traverse_depth(root_node)
#     return accumulated_vals


# def get_postorder_recursive(root_node):
#     accumulated_vals = []
#     def traverse_depth(current):
#         if not current: 
#             return
#         traverse_depth(current.left)
#         traverse_depth(current.right)
#         accumulated_vals.append(current.val)
#     traverse_depth(root_node)
#     return accumulated_vals


# def get_level_order_bfs(root_node):
#     if not root_node: 
#         return []
#     final_levels = []
#     discovery_queue = collections.deque([root_node])
#     while discovery_queue:
#         current_level_values = []
#         for _ in range(len(discovery_queue)):
#             active_node = discovery_queue.popleft()
#             current_level_values.append(active_node.val)
#             if active_node.left: 
#                 discovery_queue.append(active_node.left)
#             if active_node.right: 
#                 discovery_queue.append(active_node.right)
#         final_levels.append(current_level_values)
#     return final_levels


# def get_inorder_iterative(root_node):
#     values_output = []
#     traversal_stack = []
#     current_pointer = root_node
#     while current_pointer or traversal_stack:
#         while current_pointer:
#             traversal_stack.append(current_pointer)
#             current_pointer = current_pointer.left
#         current_pointer = traversal_stack.pop()
#         values_output.append(current_pointer.val)
#         current_pointer = current_pointer.right
#     return values_output


# def get_preorder_iterative(root_node):
#     if not root_node: 
#         return []
#     traversal_stack = [root_node]
#     values_output = []
#     while traversal_stack:
#         active_node = traversal_stack.pop()
#         values_output.append(active_node.val)
#         if active_node.right: 
#             traversal_stack.append(active_node.right)
#         if active_node.left: 
#             traversal_stack.append(active_node.left)
#     return values_output


# def get_postorder_iterative(root_node):
#     if not root_node: 
#         return []
#     traversal_stack = [root_node]
#     values_output = []
#     while traversal_stack:
#         active_node = traversal_stack.pop()
#         values_output.append(active_node.val)
#         if active_node.left: 
#             traversal_stack.append(active_node.left)
#         if active_node.right: 
#             traversal_stack.append(active_node.right)
#     return values_output[::-1]



# def compute_max_depth(root_node):
#     if not root_node: 
#         return 0
#     return 1 + max(compute_max_depth(root_node.left), compute_max_depth(root_node.right))



# def compute_min_depth(root_node):
#     if not root_node: 
#         return 0
#     if not root_node.left: 
#         return 1 + compute_min_depth(root_node.right)
#     if not root_node.right: 
#         return 1 + compute_min_depth(root_node.left)
#     return 1 + min(compute_min_depth(root_node.left), compute_min_depth(root_node.right))



# def calculate_tree_diameter(root_node):
#     maximum_span = [0]
#     def calculate_height(current):
#         if not current: 
#             return 0
#         left_span = calculate_height(current.left)
#         right_span = calculate_height(current.right)
#         maximum_span[0] = max(maximum_span[0], left_span + right_span)
#         return 1 + max(left_span, right_span)
#     calculate_height(root_node)
#     return maximum_span[0]



# def verify_balance(root_node):
#     def check_height(current):
#         if not current: 
#             return 0
#         left_h = check_height(current.left)
#         right_h = check_height(current.right)
#         if left_h == -1 or right_h == -1 or abs(left_h - right_h) > 1: 
#             return -1
#         return 1 + max(left_h, right_h)
#     return check_height(root_node) != -1



# def verify_identical_trees(tree_p, tree_q):
#     if not tree_p and not tree_q: 
#         return True
#     if not tree_p or not tree_q or tree_p.val != tree_q.val: 
#         return False
#     return verify_identical_trees(tree_p.left, tree_q.left) and verify_identical_trees(tree_p.right, tree_q.right)



# def verify_symmetry(root_node):
#     def check_mirror_reflection(left_mirror, right_mirror):
#         if not left_mirror and not right_mirror: 
#             return True
#         if not left_mirror or not right_mirror or left_mirror.val != right_mirror.val: 
#             return False
#         return (check_mirror_reflection(left_mirror.left, right_mirror.right) and 
#                 check_mirror_reflection(left_mirror.right, right_mirror.left))
#     return check_mirror_reflection(root_node, root_node) if root_node else True



# def execute_tree_inversion(root_node):
#     if not root_node: 
#         return None
#     root_node.left, root_node.right = execute_tree_inversion(root_node.right), execute_tree_inversion(root_node.left)
#     return root_node



# def search_value_in_bst(root_node, search_target):
#     if not root_node or root_node.val == search_target: 
#         return root_node
#     if search_target < root_node.val:
#         return search_value_in_bst(root_node.left, search_target)
#     return search_value_in_bst(root_node.right, search_target)


# def insert_value_into_bst(root_node, insert_target):
#     if not root_node: 
#         return BinaryTreeNode(insert_target)
#     if insert_target < root_node.val:
#         root_node.left = insert_value_into_bst(root_node.left, insert_target)
#     else:
#         root_node.right = insert_value_into_bst(root_node.right, insert_target)
#     return root_node


# def validate_bst_boundaries(root_node):
#     def enforce_range(current, floor_val, ceiling_val):
#         if not current: 
#             return True
#         if not (floor_val < current.val < ceiling_val): 
#             return False
#         return (enforce_range(current.left, floor_val, current.val) and 
#                 enforce_range(current.right, current.val, ceiling_val))
#     return enforce_range(root_node, float('-inf'), float('inf'))



# def find_bst_lowest_common_ancestor(root_node, target_p, target_q):
#     if target_p.val < root_node.val and target_q.val < root_node.val:
#         return find_bst_lowest_common_ancestor(root_node.left, target_p, target_q)
#     if target_p.val > root_node.val and target_q.val > root_node.val:
#         return find_bst_lowest_common_ancestor(root_node.right, target_p, target_q)
#     return root_node



# def transform_sorted_array_to_bst(ordered_nums):
#     if not ordered_nums: 
#         return None
#     midpoint_idx = len(ordered_nums) // 2
#     allocated_root = BinaryTreeNode(ordered_nums[midpoint_idx])
#     allocated_root.left = transform_sorted_array_to_bst(ordered_nums[:midpoint_idx])
#     allocated_root.right = transform_sorted_array_to_bst(ordered_nums[midpoint_idx+1:])
#     return allocated_root



# def find_two_sum_target_bst(root_node, sum_target):
#     discovered_elements = set()
#     def evaluate_node(current):
#         if not current: 
#             return False
#         if sum_target - current.val in discovered_elements: 
#             return True
#         discovered_elements.add(current.val)
#         return evaluate_node(current.left) or evaluate_node(current.right)
#     return evaluate_node(root_node)



# def get_min_absolute_difference_bst(root_node):
#     ordered_sequence = get_inorder_recursive(root_node)
#     return min(ordered_sequence[i] - ordered_sequence[i-1] for i in range(1, len(ordered_sequence)))



# def fetch_kth_smallest_bst(root_node, k_rank):
#     nodes_stack = []
#     active_pointer = root_node
#     while True:
#         while active_pointer:
#             nodes_stack.append(active_pointer)
#             active_pointer = active_pointer.left
#         active_pointer = nodes_stack.pop()
#         k_rank -= 1
#         if k_rank == 0: 
#             return active_pointer.val
#         active_pointer = active_pointer.right



# def evaluate_root_to_leaf_sum(root_node, residual_sum):
#     if not root_node: 
#         return False
#     if not root_node.left and not root_node.right:
#         return residual_sum == root_node.val
#     return (evaluate_root_to_leaf_sum(root_node.left, residual_sum - root_node.val) or 
#             evaluate_root_to_leaf_sum(root_node.right, residual_sum - root_node.val))



# def aggregate_left_leaves(root_node):
#     if not root_node: 
#         return 0
#     accumulation = 0
#     if root_node.left and not root_node.left.left and not root_node.left.right:
#         accumulation += root_node.left.val
#     return accumulation + aggregate_left_leaves(root_node.left) + aggregate_left_leaves(root_node.right)



# def verify_child_sum_equality(root_node):
#     return root_node.val == root_node.left.val + root_node.right.val



# def resolve_boolean_expression_tree(root_node):
#     if not root_node.left and not root_node.right:
#         return root_node.val == 1
#     if root_node.val == 2:
#         return resolve_boolean_expression_tree(root_node.left) or resolve_boolean_expression_tree(root_node.right)
#     return resolve_boolean_expression_tree(root_node.left) and resolve_boolean_expression_tree(root_node.right)


# def isolate_modes_in_bst(root_node):
#     frequency_tracker = collections.Counter(get_inorder_recursive(root_node))
#     peak_frequency = max(frequency_tracker.values())
#     return [key for key, tally in frequency_tracker.items() if tally == peak_frequency]


# def compile_merged_trees(tree_one, tree_two):
#     if not tree_one: 
#         return tree_two
#     if not tree_two: 
#         return tree_one
#     new_composite_node = BinaryTreeNode(tree_one.val + tree_two.val)
#     new_composite_node.left = compile_merged_trees(tree_one.left, tree_two.left)
#     new_composite_node.right = compile_merged_trees(tree_one.right, tree_two.right)
#     return new_composite_node


# def check_is_subtree(parent_root, potential_sub_root):
#     if not potential_sub_root: 
#         return True
#     if not parent_root: 
#         return False
#     if verify_identical_trees(parent_root, potential_sub_root): 
#         return True
#     return (check_is_subtree(parent_root.left, potential_sub_root) or 
#             check_is_subtree(parent_root.right, potential_sub_root))



# def isolate_right_side_perspective(root_node):
#     visible_values = []
#     def record_layers(current, horizon_depth):
#         if not current: 
#             return
#         if horizon_depth == len(visible_values):
#             visible_values.append(current.val)
#         record_layers(current.right, horizon_depth + 1)
#         record_layers(current.left, horizon_depth + 1)
#     record_layers(root_node, 0)
#     return visible_values



# def isolate_all_binary_paths(root_node):
#     path_strings = []
#     def map_paths(current, ongoing_string):
#         if not current: 
#             return
#         ongoing_string += str(current.val)
#         if not current.left and not current.right:
#             path_strings.append(ongoing_string)
#         else:
#             map_paths(current.left, ongoing_string + "->")
#             map_paths(current.right, ongoing_string + "->")
#     map_paths(root_node, "")
#     return path_strings



# def tally_total_nodes(root_node):
#     if not root_node:
#         return 0
#     return 1 + tally_total_nodes(root_node.left) + tally_total_nodes(root_node.right)



# def aggregate_root_to_leaf_binary_values(root_node):
#     def decode_path(current, current_binary_integer):
#         if not current: 
#             return 0
#         current_binary_integer = (current_binary_integer << 1) | current.val
#         if not current.left and not current.right:
#             return current_binary_integer
#         return decode_path(current.left, current_binary_integer) + decode_path(current.right, current_binary_integer)
#     return decode_path(root_node, 0)




# def check_univalue_integrity(root_node):
#     constant_value = root_node.val
#     def scan_consistency(current):
#         if not current: 
#             return True
#         if current.val != constant_value: 
#             return False
#         return scan_consistency(current.left) and scan_consistency(current.right)
#     return scan_consistency(root_node)




# def convert_tree_to_serialized_string(root_node):
#     if not root_node: 
#         return ""
#     serialized_expression = str(root_node.val)
#     if root_node.left or root_node.right:
#         serialized_expression += f"({convert_tree_to_serialized_string(root_node.left)})"
#     if root_node.right:
#         serialized_expression += f"({convert_tree_to_serialized_string(root_node.right)})"
#     return serialized_expression





# def check_cousins_relationship(root_node, val_x, val_y):
#     def locate_lineage(current, structural_parent, deep_level, targeted_val):
#         if not current: 
#             return None
#         if current.val == targeted_val:
#             return (structural_parent, deep_level)
#         return (locate_lineage(current.left, current, deep_level + 1, targeted_val) or 
#                 locate_lineage(current.right, current, deep_level + 1, targeted_val))
#     identity_x = locate_lineage(root_node, None, 0, val_x)
#     identity_y = locate_lineage(root_node, None, 0, val_y)
#     return identity_x[1] == identity_y[1] and identity_x[0] != identity_y[0]




# def flatten_binary_tree_to_linked_list(root_node):
#     active_pointer = root_node
#     while active_pointer:
#         if active_pointer.left:
#             sub_runner = active_pointer.left
#             while sub_runner.right:
#                 sub_runner = sub_runner.right
#             sub_runner.right = active_pointer.right
#             active_pointer.right = active_pointer.left
#             active_pointer.left = None
#         active_pointer = active_pointer.right





# def prune_leaf_nodes_with_target(root_node, elimination_target):
#     if not root_node: 
#         return None
#     root_node.left = prune_leaf_nodes_with_target(root_node.left, elimination_target)
#     root_node.right = prune_leaf_nodes_with_target(root_node.right, elimination_target)
#     if not root_node.left and not root_node.right and root_node.val == elimination_target:
#         return None
#     return root_node



# def verify_leaf_similarity(tree_root_one, tree_root_two):
#     def harvest_leaves(current):
#         if not current: 
#             return []
#         if not current.left and not current.right:
#             return [current.val]
#         return harvest_leaves(current.left) + harvest_leaves(current.right)
#     return harvest_leaves(tree_root_one) == harvest_leaves(tree_root_two)



# def discover_second_minimum_element(root_node):
#     secondary_minimum = [float('inf')]
#     absolute_minimum = root_node.val
#     def recursive_scan(current):
#         if not current: 
#             return
#         if absolute_minimum < current.val < secondary_minimum[0]:
#             secondary_minimum[0] = current.val
#         recursive_scan(current.left)
#         recursive_scan(current.right)
#     recursive_scan(root_node)
#     return secondary_minimum[0] if secondary_minimum[0] != float('inf') else -1



# def calculate_averages_of_levels(root_node):
#     processing_queue = collections.deque([root_node])
#     layer_averages = []
#     while processing_queue:
#         layer_accumulation = 0
#         layer_width = len(processing_queue)
#         for _ in range(layer_width):
#             active_node = processing_queue.popleft()
#             layer_accumulation += active_node.val
#             if active_node.left: 
#                 processing_queue.append(active_node.left)
#             if active_node.right: 
#                 processing_queue.append(active_node.right)
#         layer_averages.append(layer_accumulation / layer_width)
#     return layer_averages




# def linearize_tree_to_right_search_tree(root_node):
#     sorted_values = get_inorder_recursive(root_node)
#     structural_dummy = BinaryTreeNode(0)
#     current_builder = structural_dummy
#     for node_val in sorted_values:
#         current_builder.right = BinaryTreeNode(node_val)
#         current_builder = current_builder.right
#     return structural_dummy.right



# def search_bst_iterative(root_node, search_target):
#     current_evaluation_node = root_node
#     while current_evaluation_node and current_evaluation_node.val != search_target:
#         if search_target < current_evaluation_node.val:
#             current_evaluation_node = current_evaluation_node.left
#         else:
#             current_evaluation_node = current_evaluation_node.right
#     return current_evaluation_node

# def compute_range_sum_bst(root_node, floor_boundary, ceiling_boundary):
#     if not root_node: 
#         return 0
#     if root_node.val > ceiling_boundary:
#         return compute_range_sum_bst(root_node.left, floor_boundary, ceiling_boundary)
#     if root_node.val < floor_boundary:
#         return compute_range_sum_bst(root_node.right, floor_boundary, ceiling_boundary)
#     return (root_node.val + 
#             compute_range_sum_bst(root_node.left, floor_boundary, ceiling_boundary) + 
#             compute_range_sum_bst(root_node.right, floor_boundary, ceiling_boundary))




# def track_node_within_cloned_duplicate(original_root, cloned_root, target_node):
#     if not original_root: 
#         return None
#     if original_root == target_node: 
#         return cloned_root
#     return (track_node_within_cloned_duplicate(original_root.left, cloned_root.left, target_node) or 
#             track_node_within_cloned_duplicate(original_root.right, cloned_root.right, target_node))




# def calculate_deepest_leaves_sum(root_node):
#     processing_queue = collections.deque([root_node])
#     layer_accumulation = 0
#     while processing_queue:
#         layer_accumulation = 0
#         for _ in range(len(processing_queue)):
#             active_node = processing_queue.popleft()
#             layer_accumulation += active_node.val
#             if active_node.left: 
#                 processing_queue.append(active_node.left)
#             if active_node.right: 
#                 processing_queue.append(active_node.right)
#     return layer_accumulation



# def sum_nodes_with_even_grandparent(root_node):
#     accumulated_total = [0]
#     def traverse_lineage(current, immediate_parent, grandparent_node):
#         if not current: 
#             return
#         if grandparent_node and grandparent_node.val % 2 == 0:
#             accumulated_total[0] += current.val
#         traverse_lineage(current.left, current, immediate_parent)
#         traverse_lineage(current.right, current, immediate_parent)
#     traverse_lineage(root_node, None, None)
#     return accumulated_total[0]



# def insert_into_bst_iterative(root_node, insertion_val):
#     if not root_node: 
#         return BinaryTreeNode(insertion_val)
#     current_explorer = root_node
#     while True:
#         if insertion_val < current_explorer.val:
#             if not current_explorer.left:
#                 current_explorer.left = BinaryTreeNode(insertion_val)
#                 break
#             current_explorer = current_explorer.left
#         else:
#             if not current_explorer.right:
#                 current_explorer.right = BinaryTreeNode(insertion_val)
#                 break
#             current_explorer = current_explorer.right
#     return root_node



# def delete_node_from_bst(root_node, target_key):
#     if not root_node: 
#         return None
#     if target_key < root_node.val:
#         root_node.left = delete_node_from_bst(root_node.left, target_key)
#     elif target_key > root_node.val:
#         root_node.right = delete_node_from_bst(root_node.right, target_key)
#     else:
#         if not root_node.left: 
#             return root_node.right
#         elif not root_node.right: 
#             return root_node.left
#         minimum_successor = root_node.right
#         while minimum_successor.left:
#             minimum_successor = minimum_successor.left
#         root_node.val = minimum_successor.val
#         root_node.right = delete_node_from_bst(root_node.right, root_node.val)
#     return root_node



# def verify_single_root_validity(node_collection):
#     incoming_degree_registry = {element: 0 for element in node_collection}
#     for element in node_collection:
#         if element.left: 
#             incoming_degree_registry[element.left] += 1
#         if element.right: 
#             incoming_degree_registry[element.right] += 1
#     root_candidates = [element for element, degree in incoming_degree_registry.items() if degree == 0]
#     return len(root_candidates) == 1