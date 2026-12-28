"""
In a single assignment statement, create the linked list Harry -> Ron -> Hermione.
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

# Add your assignment statement here
#head = Node("Harry", Node("Ron", Node("Hermione")))

# print_linked_list(head)

"""
Expected Output:

Harry -> Ron -> Hermione
"""

"""
It's almost the end of the year, and Gryffindor students want to see if they have any competition for first place. Given the head of a linked list house_points and the Gryffindor's score, return the frequency of score in the list.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

class Node:
    def __init__(self, house, score, next=None):
        self.house = house
        self.value = score
        self.next = next

# For testing
def print_linked_list(head):
    current = head
    while current:
        print((current.house, current.value), end=" -> " if current.next else "\n")
        current = current.next

def count_element(house_points, score):
    freq = {}

    while house_points:
        if house_points.value in freq:
            freq[house_points.value] += 1
        else:
            freq[house_points.value] = 1
        house_points = house_points.next
    if score not in freq:
        return 0
    return freq[score]

house_points = Node("Gryffindor", 600, 
                Node("Ravenclaw", 300,
                    Node("Slytherin", 500,
                        Node("Hufflepuff", 600))))                  

# print(count_element(house_points, 600))
# time complexity O(n) iterating the linked list
# space complexity O(k) where k is distinct value scores

"""
Example Output:

2
"""


"""
You are practicing the accuracy of your spellwork by trying to extract the middle-most ingredient in a line of potions. Given the head of a linked list, potions, use a variation of the two-pointer technique to return the middle potion. If there are two middle nodes, return the potion of the second middle node.

The two-pointer variation you should use is called the 'slow and fast pointer' or 'tortoise and the hare' technique. In this variation, a slow and a fast pointer are incremented at different rates.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

class Node:
    def __init__(self, potion, next=None):
        self.potion = potion
        self.next = next

# For testing
def print_linked_list(head):
    current = head
    while current:
        print(current.potion, end=" -> " if current.next else "\n")
        current = current.next

def find_middle_potion(potions):
    if not potions:
        return None

    slow = potions
    fast = potions

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow.potion

potions1 = Node("Poison Antidote", Node("Shrinking Solution", Node("Trollblood Tincture")))
potions2 = Node("Elixir of Life", Node("Sleeping Draught", Node("Babbling Beverage", Node("Aging Potion"))))

# print(find_middle_potion(potions1))
# print(find_middle_potion(potions2))
# time complexity O(n) space O(1)
"""
Example Output:

Shrinking Solution
Babbling Beverage
"""

"""
A spell gone wrong has reversed time! Write a function reverse() that accepts the head of a singly linked list events and restores order by reversing the order of elements. Return the head of the reversed list.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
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

# def reverse(events):
#     if not events:
#         return 
#     nodes = []
#     while events:
#         nodes.append(events)
#         events = events.next

#     events = nodes[-1]
#     cur = events
#     for i in range(len(nodes)-2,-1, -1):
#         cur.next = nodes[i]
#         cur = cur.next
#     cur.next = None
#     return events
# time and space complexity O(n)
def reverse(events):
    prev = None
    current = events
    while current:
        nxt = current.next
        current.next = prev
        prev=current
        current=nxt
    return prev
events = Node("Potion Brewing", 
            Node("Spell Casting", 
                Node("Wand Making", 
                    Node("Dragon Taming", 
                        Node("Broomstick Flying")))))

#print_linked_list(reverse(events))        
# time complexity O(n) and space complexity O(1)
"""
Example Output:

Broomstick Flying -> Dragon Taming -> Wand Making -> Spell Casting -> Potion Brewing
"""


"""
You think another bit of wonky spell casting may have left your enchanted mirror broken. Write a function is_mirrored() to test if your mirror successfully reflects objects back. The function accepts the head of a linked list and should return True if the values of the linked list read the same backwards and forwards, and False otherwise.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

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

def is_mirrored(head):
    stack = []
    cur = head
    while cur:
        stack.append(cur)
        cur = cur.next
    cur = head
    while cur:
        if stack.pop().value != cur.value:
            return False
        cur = cur.next
    return True
# time and space complexity O(n)
def reversefromhalfway(half):
    prev = None
    current = half

    while current:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev

## multiple pass solution 
def is_mirrored(head):
    halfway = head
    fast = head

    while fast and fast.next:
        halfway = halfway.next
        fast = fast.next.next

    halfway = reversefromhalfway(halfway)
    cur = head
    while halfway:
        if halfway.value != cur.value:
            return False
        halfway = halfway.next
        cur = cur.next
    return True
# time complexity O(n) space O(1)
list1 = Node("Phoenix", Node("Dragon", Node("Phoenix")))
list2 = Node("Werewolf", Node("Vampire", Node("Griffin")))

# print(is_mirrored(list1))
# print(is_mirrored(list2))

"""
Example Output:

True
False
"""


"""
In a nearby enchanted forest, magical paths sometimes loop back on themselves, creating never-ending cycles. Write a function loop_start() to help you keep your way. The function accepts the head of a linked list path_start and returns the value of the node where the cycle starts. If the path has no cycle, return None.

A linked list has a cycle if, at some point in the list, the node’s next pointer points back to a previous node in the list.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.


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

def loop_start(path_start):
    slow = path_start
    fast = path_start
    # find where the two pointers meet
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None
    
    slow = path_start
    # moving the both pointers by one step reveals where the cycle starts
    while slow is not fast:
        slow = slow.next
        fast = fast.next

    return slow.value
#time complexity O(n) space O(1)
path_start = Node("Mystic Falls")
waypoint1 = Node("Troll's Bridge")
waypoint2 = Node("Elven Arbor")
waypoint3 = Node("Fairy Glade")

path_start.next = waypoint1
waypoint1.next = waypoint2
waypoint2.next = waypoint3
waypoint3.next = waypoint1

print(loop_start(path_start))

"""
Example Output:

Troll's Bridge

"""

"""
You're a detective and have been given an anonymous tip on your latest case, but something about it seems fishy - you suspect the clue might be a red herring meant to send you around in circles. Write a function is_circular() that accepts the head of a singly linked list clues and returns True if the tail of the linked list points at the head of the linked list. Otherwise, return False.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def is_circular(clues):
    head = clues
    run = clues.next

    while run:
        if head is run:
            return True
        run = run.next
    return False

# time complexity O(n)
#space complexity O(1)
clue1 = Node("The stolen goods are at an abandoned warehouse")
clue2 = Node("The mayor is accepting bribes")
clue3 = Node("They dumped their disguise in the lake")
clue1.next = clue2
clue2.next = clue3
clue3.next = clue1

#print(is_circular(clue1))

"""
Example Output:

True
"""

"""
As a trail worker, you've been tasked with measuring the length of a loop trail that circles back to its starting point. Given the head of a linked list trailhead where each node represents a trail marker and the last marker points back to the first marker, return the length of the trail. Assume the length of the trail is equal to the number of markers.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def trail_length(trailhead):
    if not trailhead:
        return 0
    count = 1
    head = trailhead
    run = trailhead.next

    while run:
        if run is head:
            break
        count += 1
        run = run.next
    return count

# time complexity O(n)
#space complexity O(1)

marker1 = Node("Marker 1")
marker2 = Node("Marker 2")
marker3 = Node("Marker 3")
marker1.next = marker2
marker2.next = marker3
marker3.next = marker1

#print(trail_length(marker1))

"""
Example Output:

3
"""

"""
While maintaining a trail, you discover that some parts of the path loop back on themselves, creating confusing detours. Given the head of a linked list that may contain cycles trailhead, wite a function that removes any loops/cycles in the trail ensuring a clear, straightforward path. Return the head of the cleared trail.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# For testing - careful this will cause an infinite loop when used on a list w/cycles
def print_linked_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "\n")
        current = current.next

def clear_trail(trailhead):
	# find where the two pointers meet
    slow = trailhead
    fast = trailhead

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            break
    else:
        return trailhead
# find where the loop starts and stop one step early

    slow = trailhead
    # handles if cycle starts at the head
    if slow is fast:
        while fast.next is not slow:
            fast = fast.next
        fast.next = None
    else:
        # cycle starts after the head
        while fast.next is not slow.next:
            slow = slow.next
            fast = fast.next
        fast.next = None

    return trailhead
# time complexity O(n) space complexity O(1)
marker1 = Node("Trailhead")
marker2 = Node("Trail Fork")
marker3 = Node("The Falls")
marker4 = Node("Peak")
marker1.next = marker2
marker2.next = marker3
marker3.next = marker4
marker4.next = marker2

#print_linked_list(clear_trail(marker1))

"""
Example Output:

Trailhead -> Trail Fork -> The Falls -> Peak
"""

"""
When clearing an old trail, you notice some markers have been placed more than once, confusing hikers. Given the head of a sorted linked list of numbered trail markers, trailhead, write a function that removes all duplicate markers, keeping only the unique ones. Return the head of the updated trail.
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

def remove_duplicate_markers(trailhead):
    if not trailhead:
        return None

    dummy = Node(None, trailhead)
    prev = dummy
    cur = trailhead
    run = trailhead.next

    while run:
        if cur.value == run.value:

            while run and cur.value == run.value:
                cur = cur.next
                run = run.next

            cur = run
            prev.next = cur

            if run:
                run = cur.next
        else:
            prev = cur
            cur = cur.next
            run = run.next

    return dummy.next


trailhead = Node(1, Node(1, Node(3, Node(3, Node(4)))))

#print_linked_list(remove_duplicate_markers(trailhead))

"""
Example Output:

1 -> 2 -> 4
Explanation: 3 appears more than once so it is deleted from the list
"""

"""
You are working with local foresters on a section of trail through local wilderness with particularly dense forests. The foresters recommend doing controlled burns on certain sections of the forest to help decrease severe wildfire risk and promote biodiversity which means certain parts of the trail will be off limits for the upcoming season. Given the head of a linked list of trail markers, trailhead and two integers m and n, write a function to traverse the trail, keeping only the first m markers, and then removing the next n markers. Continue this pattern until the end of the trail is reached. Return the head of the updated trail.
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

def selective_trail_clearing(trailhead, m, n):
    if n == 0:
        return trailhead
    if m == 0:
        return None
    
    cur = Node(None,trailhead)
    skip = 0
    remove = 1
    while cur:

        while skip < m:
            cur = cur.next
            skip += 1
            if not cur:
                return trailhead
        skip = 0
        if not cur.next:
            return trailhead
        temp = cur.next
        while remove < n:
            temp = temp.next
            remove+=1
            if not temp:
                cur.next = None
                return trailhead
        remove = 1
        cur.next = temp.next

    return trailhead

trailhead = Node(1, Node(2, Node(3, Node(4, Node(5, Node(6, Node(7, Node(8, Node(9, Node(10, Node(11, Node(12, Node(13)))))))))))))

#print_linked_list(selective_trail_clearing(trailhead, 2, 3))

"""
Example Output:

1 -> 2 -> 6 -> 7 -> 11 -> 12
Explanation: Keep the first (m = 2) nodes starting from the head of the linked List  
(1 -> 2) show in black nodes.
Delete the next (n = 3) nodes (3 -> 4 -> 5) show in red nodes.
Continue with the same procedure until reaching the tail of the Linked List.
"""

"""
You are hiking on a trail that has a geocache hidden at each marker. Each cache is also labeled with a 0 or 1. The geocaches are arranged in a sequence, forming a binary code that represents the coordinates of a special, hidden cache. The most significant bit is at the first marker on the trail. Given the head of a linked list cache_labels representing the sequence of 0s and 1s you found at each marker, write a function locate_cache() that decodes the sequence and returns the decimal value of the hidden cache's coordinates.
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

def locate_cache(cache_labels):
    head = cache_labels
    bits = []
    while head:
        bits.append(str(head.value))
        head = head.next
    return int("".join(bits), base=2)

# using matimatical method
def locate_cache(cache_labels):
    # every time you see a git mutliply the accumulated value by 2 and add 1
    head = cache_labels
    accum = 0
    while head:
        accum *= 2
        accum += head.value
        head = head.next
    return accum
cache_labels = Node(1, Node(0, Node(1))) # 101 base 2

#print(locate_cache(cache_labels))

"""
Example Output:

5
Explanation: (101) in base 2 = (5) in base 10
"""


"""
While constructing a new trail, you’ve set up several segments separated by temporary markers. Once the segments are ready, you want to merge them into continuous trails. Given the head of a linked list of trail markers trailhead, merge the nodes between the temporary markers (0s) by summing their values into a single marker. The final trail should not contain any temporary markers. Return the head of the merged trail.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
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

def merge_trail(trailhead):
    cur = trailhead
    
    head = None
    temp = None

    while cur:
        val = 0
        while cur and cur.value == 0:
            cur = cur.next

        while cur and cur.value != 0:
            val += cur.value
            cur = cur.next

        if val != 0:
            if not head:
                temp = head = Node(val)             
            else:
                temp.next = Node(val)
                temp = temp.next
       
    return head                        
trail1 = Node(0, Node(3, Node(1, Node(0, Node(4, Node(5, Node(2, Node(0))))))))
trail2 = Node(0, Node(1, Node(0, Node(3, Node(0, Node(2, Node(2, Node(0))))))))
# time complexity O(n) space complexity O(m) where m is number of streaches of nodes between nodes of value 0
print_linked_list(merge_trail(trail1))
print_linked_list(merge_trail(trail2))

"""
Example Output:

4 -> 11
Example 1 Explanation: 
The modified list contains
- The sum of the nodes marked in green: 3 + 1 = 4.
- The sum of the nodes marked in red: 4 + 5 + 2 = 11.

1 -> 3 -> 4
Example 2 Explanation: The modified list contains
- The sum of the nodes marked in green: 1 = 1.
- The sum of the nodes marked in red: 3 = 3.
- The sum of the nodes marked in yellow: 2 + 2 = 4.

"""

