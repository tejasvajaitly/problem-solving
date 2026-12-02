"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        q = deque()
        q.append(node)
        adjacencyList = {node.val: []}
        clones = {}


        while q:
            for n in range(len(q)):
                n = q.popleft()

                for neighbor in n.neighbors:
                    adjacencyList[n.val].append(neighbor.val)
                    if neighbor.val not in adjacencyList:
                        q.append(neighbor)
                        adjacencyList[neighbor.val] = []
        
        for val, neighbors in adjacencyList.items():
            clones[val] = Node(val)
        
        for val, neighbors in adjacencyList.items():
            for neighbor in neighbors:
                clones[val].neighbors.append(clones[neighbor])
        

        return clones[node.val]
        
        


        