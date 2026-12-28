"""
In the kingdom of Codepathia, the queen determines how many resources to distribute to a village based on its class. A village's class is equal to the number of digits in its population. Given an integer population, write a function get_village_class() that returns the number of digits in population.

Implement the solution iteratively.
Implement the solution recursively.
"""

def get_village_class_iterative(population):
    digigts = 1
    while population >= 10:
        digigts += 1
        population //=10
    return digigts

def get_village_class_recursive(population):
    if population < 10:
        return 1

    return 1 + get_village_class_recursive(population // 10)

# the time complexity for both is O(n) because each iteration reduces the remaining 
# numerical value by a factor of  10 EX. 432000 → 43200 → 4320 → 432 → 43 → 4
# print(get_village_class_iterative(432))
# print(get_village_class_recursive(432))
# print(get_village_class_iterative(9))
# print(get_village_class_recursive(9))

"""
Example Output:

3
3
1
1
"""

"""
In a faraway kingdom, a castle is surrounded by multiple defensive walls, where each wall is nested within another. Given a list of lists walls where each list [] represents a wall, write a recursive function count_walls() that returns the total number of walls.

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""
def count_walls(walls):
    if not walls:
        return 1
    return 1 + count_walls(walls[-1])

walls = ["outer", ["inner", ["keep", []]]]

# time complexity O(n) where n is the number of nested []
# space complexity O(n) 
# print(count_walls(walls))
# print(count_walls([]))

"""
Example Output:

4
1

"""


"""
A wizard is deciphering an ancient scroll and needs to reverse the letters in a word to reveal a hidden message. Write a recursive function to reverse the letters in a given scroll and returns the reversed scroll. Assume scroll only contains alphabetic characters.

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""

def reverse_scroll(scroll):
    return reverser(scroll, "")

def reverser(scroll, reversed):
    if not scroll:
        return reversed
    reversed += scroll[-1]
    return reverser(scroll[:-1], reversed)
# print(reverse_scroll("cigam"))
# print(reverse_scroll("lleps"))
# time and space complexity O(n^2)

def reverse_scroll_optimized(scroll):
    result = []

    def reverser(i):
        if i < 0:
            return

        result.append(scroll[i])
        reverser(i - 1)

    reverser(len(scroll) - 1)

    return "".join(result)
# time and space complexity O(n)

"""
Example Output:

magic
spell

"""

"""
Queen Ada is superstitious and believes her children will only have good fortune if their name is symmetrical and reads the same forward and backward. Write a recursive function that takes in a string comprised of only lowercase alphabetic characters name and returns True if the name is palindromic and False otherwise.

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""

def is_palindrome(name):
    def check(name, left, right):
        if right <= left:
            return True
        if name[left] != name[right]:
            return False
        return check(name, left+1, right-1)
    return check(name, 0, len(name)-1)

# print(is_palindrome("eve"))
# print(is_palindrome("ling"))
# print(is_palindrome(""))

"""
Example Output:

True
False
True
"""

"""
The court magician is practicing a spell that doubles its power with each incantation. Given an integer initial_power and a non-negative integer n, write a recursive function that doubles initial_power n times.

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.

"""

def double_power(initial_power, n):
    if n <= 0:
        return initial_power
    return double_power(initial_power * 2, n-1)


# print(double_power(5, 3))
# print(double_power(7, 2))

"""
Time and space complexity O(n)
"""
"""
Example Output

40
Example 1 Explanation: 5 doubled 3 times: 5 -> 10 -> 20 -> 40

28
Example 2 Explanation: 7 doubled 2 times: 7 -> 14 -> 28
"""

"""
A knight is traveling along a path marked by stones, and each stone has a number on it. The knight must check if the numbers on the stones form a strictly increasing sequence. Write a recursive function to determine if the sequence is strictly increasing.

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""

def is_increasing_path(path):
    def check(path, left, right, limit):
        if right >= limit:
            return True

        if path[left] >= path[right]:
            return False
        return check(path, left+1, right+1, limit)
    return check(path, 0, 1, len(path))

# space and time complexity O(n)
# print(is_increasing_path([1, 2, 3, 4, 5]))
# print(is_increasing_path([3, 5, 2, 8]))


"""
Example Output

True
False
"""


"""
In the kingdom's grand tournament, knights compete in a series of challenges. A knight's performance in the challenge is represented by a string challenges, where a success is represented by an S and each other outcome (like a draw or loss) is represented by an "O". Write a recursive function to find the length of the longest consecutive streak of successful challenges ("S").

Evaluate the time complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time complexity.
"""

def longest_streak(challenges, current_length=0, max_length=0):
    def check(challenges, current_length, max_length, index):
        if index >= len(challenges):
            if current_length > max_length:
                return current_length
            return max_length
        if challenges[index] == "O":
            if current_length > max_length:
                max_length = current_length
            return check(challenges, 0, max_length, index+1) 
        else:
            return check(challenges, current_length+1, max_length, index+1)
    return check(challenges, 0,0,0)

# space and time complexity O(n)
# print(longest_streak("SSOSSS"))
# print(longest_streak("SOSOSOSO"))

"""
Example Output:

3
1

"""

"""
A magician can double a spell's power if they merge two incantations together. Given the heads of two linked lists spell_a and spell_b where each node in the lists contains a spell segment, write a recursive function weave_spells() that weaves spells in the pattern:

a1 -> b1 -> a2 -> b2 -> a3 -> b3 -> ...

"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# For testing
def print_linked_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "\n")
        current = current.next

def weave_spells(spell_a, spell_b):
    if not spell_a:
        return spell_b
    def weave(spell_a, cur, nxt, b):
        if not nxt:
            cur.next = b
            return spell_a
        if not b:
            return spell_a
        temp = b.next
        cur.next = b
        cur = cur.next
        cur.next = nxt

        return weave(spell_a, cur.next, nxt.next, temp)
        
    return weave(spell_a, spell_a, spell_a.next, spell_b)

spell_a = Node('A', Node('C', Node('E')))
spell_b = Node('B', Node('D', Node('F')))

print_linked_list(weave_spells(spell_a, spell_b))

"""
Example Output:

A -> B -> C -> D -> E -> F
"""