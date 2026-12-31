"""
Given the following TreeNode class, create the binary tree depicted below. The text representing each node should be used as the value.

The root, or topmost node in the tree TreeNode("Poseidon") has been provided for you.

            Poseidon
          /         \
      Atlantis      Oceania
      /     \       /     \
  Coral     Pearl  Kelp    Reef

"""
from collections import deque
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

root = TreeNode("Poseidon")
# Add your code here
atlantis = TreeNode("Atlantis", left=TreeNode("Coral"), right=TreeNode("Pearl"))
oceania = TreeNode("Oceania", left=TreeNode("Kelp"), right=TreeNode("Reef"))
root.left = atlantis
root.right = oceania

def print_tree(root):
    if not root:
        return "Empty"
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    while result and result[-1] is None:
        result.pop()
    print(result)
# print_tree(root)

"""
Given the root of a binary tree that has at most three nodes: the root, its left child, and its right child.

Return True if the root's children are twins (have equal value) and False otherwise. If the root has no children, return False.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right
def mertwins(root):
    if not root or not root.left or not root.right:
        return False
    return root.right.val == root.left.val
root1 = TreeNode("Mermother", TreeNode("Coral"), TreeNode("Coral"))
root2 = TreeNode("Merpapa", TreeNode("Calypso"), TreeNode("Coral"))
root3 = TreeNode("Merenby", None, TreeNode("Calypso"))
# print(mertwins(root1))
# print(mertwins(root2))
# print(mertwins(root3))

# space and time complexity O(1)
"""
Example Output:

True
False
False
"""

"""
Poseidon has received advice on an important matter from his council of advisors. Help him evaluate the advice from his council to make a final decision. You are given the advice as the root of a binary tree representing a boolean expression that has at most three nodes. The root may have exactly 0 or 2 children.

Leaf nodes have a boolean value of either True or False.
Non-leaf nodes have a string value of either AND or OR.
The evaluation of a node is as follows:

If the node is a leaf node, the evaluation is the value of the node, i.e. True or False.
Otherwise evaluate the node's two children and apply the boolean operation of its value with the children's evaluations.
Return the boolean result of evaluating the root node.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def get_decision(root):
  if not root:
      return False
  if isinstance(root.val, bool):
      return root.val

  # assumes both childs are not None
  if root.val == "OR":
      return root.right.val or root.left.val
  else:
      return root.right.val and root.left.val
expression1 = TreeNode("OR", TreeNode(True), TreeNode(False))
expression2 = TreeNode(False)

# print(get_decision(expression1))
# print(get_decision(expression2))

# space and time complexity O(1)
"""
Example Output:

True
False
"""

"""
You are given the root of a binary tree representing possible route through a system of sea caves. You recall that so long as you take the leftmost branch at every fork in the route, you'll find your way back home. Write a function leftmost_path() that returns an array with the value of each node in the leftmost path. If there is no left child, return only the root node value (the leftmost path in this case is just the root node).

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity. Assume the input tree is balanced when calculating time complexity.

"""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def leftmost_path(root):
    temp = root
    lst = []
    while temp:
        lst.append(temp.val)
        temp = temp.left
    return lst

# time and space complexity O(n) where n is the number of nodes on the left of root and all of its subtrees
# if the tree is balanced O(log n)
system_a = TreeNode("CaveA", 
                  TreeNode("CaveB", TreeNode("CaveD"), TreeNode("CaveE")), 
                          TreeNode("CaveC", None, TreeNode("CaveF")))
system_b = TreeNode("CaveA", None, TreeNode("CaveB", None, TreeNode("CaveC")))

# print(leftmost_path(system_a))
# print(leftmost_path(system_b))

"""
Example Output:

['CaveA', 'CaveB', 'CaveD']
['CaveA']

"""

"""
If you implemented leftmost_path() iteratively in the previous problem, implement it recursively. If you implemented it recursively, implement it iteratively.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity. Assume the input tree is balanced when calculating time complexity.
"""

def leftmost_path(root):
    def leftnodes(root, lst):
        if not root:
            return lst
        lst.append(root.val)
        return leftnodes(root.left, lst)
    return leftnodes(root, [])

# print(leftmost_path(system_a))
# print(leftmost_path(system_b))

# time and space complexity O(log n)
"""
Example Output:

['CaveA', 'CaveB', 'CaveD']
['CaveA']
"""

"""
You are exploring a vast coral reef system. The reef is represented as a binary tree, where each node corresponds to a specific coral formation. You want to document the reef as you encounter it, starting from the root or main entrance of the reef.

Write a function explore_reef() that performs a preorder traversal of the reef and returns a list of the names of the coral formations in the order you visited them. In a preorder exploration, you explore the current node first, then the left subtree, and finally the right subtree.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity. Assume the input tree is balanced when calculating time complexity.

"""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def explore_reef(root):
    lst = []
    def dfs_pre_order(root):
        if not root:
            return 
        lst.append(root.val)
        dfs_pre_order(root.left)
        dfs_pre_order(root.right)
       
    dfs_pre_order(root)
    return lst
# both time and space complexity O(n)
reef = TreeNode("CoralA", 
                TreeNode("CoralB", TreeNode("CoralD"), TreeNode("CoralE")), 
                          TreeNode("CoralC"))

#print(explore_reef(reef))

"""
Due to climate change, you have noticed that coral has been dying in the reef near Atlantis. You want to ensure there is still a healthy level of coral in the reef. Given the root of a binary tree where each node represents a coral in the reef, write a function count_coral() that returns the number of corals in the reef.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity. Assume the input tree is balanced when calculating time complexity.
"""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def count_coral(root):
        ct = 0
        def dfs_pre_order(root):
            nonlocal ct
            if not root:
                return 
            ct += 1
            dfs_pre_order(root.left)
            dfs_pre_order(root.right)
        
        dfs_pre_order(root)
        return ct
def count_coral(root):
    if not root:
        return 0

    return 1 + count_coral(root.left) + count_coral(root.right)
reef1 = TreeNode("Staghorn", 
                TreeNode("Sea Fan", TreeNode("Bubble", TreeNode("Fire")), TreeNode("Table")),
                        TreeNode("Sea Whip", TreeNode("Star")))
reef2 = TreeNode("Fire", 
                TreeNode("Black"), 
                        TreeNode("Star", 
                                  TreeNode("Lettuce", None, TreeNode("Sea Whip"))))

# print(count_coral(reef1))
# print(count_coral(reef2))

"""
Example Output:

7
5

"""

"""
Given the root of a binary tree that represents different sections of the ocean, write a function count_ocean_layers() that returns the depth of the ocean. The depth or height of the tree can be defined as the number of nodes on the longest path from the root node to a leaf node.

Evaluate the time complexity of your function. Define your variables and provide a rationale for why you believe your solution has the stated time complexity. Assume the input tree is balanced when calculating time complexity.
"""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def ocean_depth(root):
   
    if not root:
        return 0

    left = ocean_depth(root.left)
    right = ocean_depth(root.right)
    return 1 + max(left, right)

ocean = TreeNode("Sunlight", 
                TreeNode("Twilight", 
                        TreeNode("Abyss", 
                                TreeNode("Trenches")), TreeNode("Anglerfish")),
                                        TreeNode("Squid", TreeNode("Giant Squid")))
tidal_zones = TreeNode("Spray Zone", 
                      TreeNode("Beach"), 
                              TreeNode("High Tide", 
                                      TreeNode("Middle Tide", None, TreeNode("Low Tide"))))

# time complexiyt O(n) space O(log n)
print(ocean_depth(ocean))
print(ocean_depth(tidal_zones))

"""
Example Output:

4
4
"""