# from typing import List
# from collections import defaultdict, deque

# class GraphPatternsSolution:
#     def find_star_graph_center(self, edge_list: List[List[int]]) -> int:
#         node_u1, node_v1 = edge_list[0]
#         node_u2, node_v2 = edge_list[1]        
#         if node_u1 == node_u2 or node_u1 == node_v2:
#             return node_u1
#         return node_v1


#     def find_town_judge(self, total_people: int, trust_relationships: List[List[int]]) -> int:
#         if total_people == 1 and not trust_relationships:
#             return 1    
#         trust_score_registry = [0] * (total_people + 1) 
#         for citizen_u, trusted_v in trust_relationships:
#             trust_score_registry[citizen_u] -= 1  
#             trust_score_registry[trusted_v] += 1              
#         for person_id in range(1, total_people + 1):
#             if trust_score_registry[person_id] == total_people - 1:
#                 return person_id              
#         return -1



#     def has_valid_path(self, total_vertices: int, edge_list: List[List[int]], source_node: int, destination_node: int) -> bool:
#         adjacency_list = defaultdict(list)
#         for node_u, node_v in edge_list:
#             adjacency_list[node_u].append(node_v)
#             adjacency_list[node_v].append(node_u)            
#         traversal_queue = deque([source_node])
#         visited_nodes = {source_node}        
#         while traversal_queue:
#             current_node = traversal_queue.popleft() 
#             if current_node == destination_node:
#                 return True      
#             for neighboring_node in adjacency_list[current_node]:
#                 if neighboring_node not in visited_nodes:
#                     visited_nodes.add(neighboring_node)
#                     traversal_queue.append(neighboring_node)          
#         return False



#     def execute_flood_fill(self, image_grid: List[List[int]], start_row: int, start_col: int, target_color: int) -> List[List[int]]:
#         original_color = image_grid[start_row][start_col]
#         if original_color == target_color:
#             return image_grid
            
#         total_rows, total_cols = len(image_grid), len(image_grid[0])
        
#         def perform_depth_first_fill(current_row: int, current_col: int):
#             if (current_row < 0 or current_col < 0 or 
#                 current_row >= total_rows or current_col >= total_cols or 
#                 image_grid[current_row][current_col] != original_color):
#                 return
                
#             image_grid[current_row][current_col] = target_color
            
#             perform_depth_first_fill(current_row + 1, current_col)
#             perform_depth_first_fill(current_row - 1, current_col)
#             perform_depth_first_fill(current_row, current_col + 1)
#             perform_depth_first_fill(current_row, current_col - 1)
            
#         perform_depth_first_fill(start_row, start_col)
#         return image_grid


    


#     def calculate_island_perimeter(self, map_grid: List[List[int]]) -> int:
#         total_rows = len(map_grid)
#         total_cols = len(map_grid[0])
#         total_perimeter = 0
        
#         for row_idx in range(total_rows):
#             for col_idx in range(total_cols):
#                 if map_grid[row_idx][col_idx] == 1:
#                     total_perimeter += 4
                    
#                     if row_idx > 0 and map_grid[row_idx - 1][col_idx] == 1:
#                         total_perimeter -= 2
                        
#                     if col_idx > 0 and map_grid[row_idx][col_idx - 1] == 1:
#                         total_perimeter -= 2
                        
#         return total_perimeter