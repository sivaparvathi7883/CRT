# hash_table={}
# for i in range(len(nums)):
#     c=T-nums[i]
#     if c not in hash_table:
#         hash_table[nums]=i
#     else:
#         return[i,hash_table[c]]

# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:
#         hash_table={}
#         for num in nums:
#             if num in hash_table:
#                 return True
#             hash_table[num]=1
#         return False

# s = "silent"
# count = {}
# for ch in s:
#     count[ch] = count.get(ch, 0) + 1
# print(count)

# s ="silent"
# dict = {}
# for ch in s:
#     if ch in dict:
#         dict[ch] = dict[ch] + 1
#     else:
#         dict[ch] = 1
# print(dict)

# if len(s)==len(t):
#     return False
#     cont={}
#     for char in s:
#         count[char]=count.get(char,0)+1
#     print(count)

# s = "silent"
# t = "listen"
# if len(s) != len(t):
#     print(False)
# else:
#     count = {}
#     for char in s:
#         count[char] = count.get(char, 0) + 1
#     for char in t:
#         if char not in count:
#             print(False)
#             break
#         count[char] -= 1
#     else:
#         print(True)



from collections import deque

def build_graph(n, edges):
    graph = [[0] * n for _ in range(n)]
    for u, v in edges:
        graph[u][v] = 1
        graph[v][u] = 1
    return graph


def print_graph(graph):
    print("Adjacency Matrix:")
    for row in graph:
        print(row)


def dfs(graph, start):
    n = len(graph)
    visited = [False] * n
    stack = [start]

    print("DFS Traversal:")

    while stack:
        node = stack.pop()

        if not visited[node]:
            visited[node] = True
            print(node, end=" ")

           
            for i in range(n - 1, -1, -1):
                if graph[node][i] == 1 and not visited[i]:
                    stack.append(i)

    print()

def bfs(graph, start):
    n = len(graph)
    visited = [False] * n

    q = deque([start])
    visited[start] = True

    print("BFS Traversal:")

    while q:
        node = q.popleft()
        print(node, end=" ")

        for i in range(n):
            if graph[node][i] == 1 and not visited[i]:
                visited[i] = True
                q.append(i)

    print()


# ---------------- DRIVER CODE ----------------
if __name__ == "__main__":
    edges = [
        [1, 0],
        [2, 3],
        [1, 2]
    ]

    n = 4
    graph = build_graph(n, edges)

    print_graph(graph)
    print()

    dfs(graph, 0)
    bfs(graph, 0)