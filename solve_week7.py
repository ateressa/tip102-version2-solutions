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

#print_linked_list(weave_spells(spell_a, spell_b))

"""
Example Output:

A -> B -> C -> D -> E -> F
"""

"""
Abby Lee of Dance Moms is looking for the perfect song to choreograph a group routine to and needs a song of a specified length. Given a specific song length length and a list of song lengths playlist sorted in ascending order, use the binary search algorithm to return the index of the song in playlist with length. If no song with the target length exists, return -1.

"""

def find_perfect_song(playlist, length):
    left = 0
    right = len(playlist) -1
    mid = len(playlist) // 2

    while left <= right:
        if playlist[mid] == length:
            return mid
        elif playlist[mid] < length:
            left = mid + 1
        else:
            right = mid - 1
        mid = (left + right) // 2
    return -1

# print(find_perfect_song([101, 102, 103, 104, 105], 103))
# print(find_perfect_song([201, 202, 203, 204, 205], 206))
"""
Example Output:
2
-1
"""

"""
Your favorite artist is doing a short residency in your city and you're hoping to attend one of their concerts! But because of school, you're only free one day this month 😭. Given a sorted list of integers tour_dates representing the days this month your favorite artist is playing, and an integer available representing the day you are available, write a recursive function can_attend() that returns True if you will be able to attend one of their concerts (some date in tour_dates matches available) and False otherwise.

Your solution must have O(log n) time complexity.
"""

def can_attend(tour_dates, available):
    def check(dates, choice, left, right, mid):
        if right < left:
            return False
        if dates[mid] == choice:
            return True
        if dates[mid] < choice:
            return check(dates, choice, mid+1, right, (mid+1+right)//2)
        else:
            return check(dates, choice, left, mid-1, (mid-1+left)//2)
    return check(tour_dates, available, 0, len(tour_dates)-1, len(tour_dates) //2)

# print(can_attend([1, 3, 7, 10, 12], 12))
# print(can_attend([1, 3, 7, 10, 12], 5))

"""
Example Output:

True
False
"""

"""
Given a non-negative integer x, use binary search to return the square root of x rounded down to the nearest integer. The returned integer should be non-negative as well.

You may not use any built-in exponent function or operator. You may not use any external libraries like math.

For example, do not use pow(x, 0.5) or x ** 0.5.
Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""
def my_sqrt(x):
    left = 0
    right = x
    mid = x // 2

    while left <= right:
        if mid * mid == x:
            return mid
        if mid * mid < x:
            left = mid + 1
        else:
         right = mid -1
        mid = (left + right) // 2
    return left - 1

# space complexity O(n) time O(log n)
# print(my_sqrt(4))
# print(my_sqrt(8))

"""
Example Output:

2
2
Example 2 Explanation: The square root of 8 is 2.82842..., and since we round it down 
to the nearest integer, the answer is 2. 
"""


"""
You're helping manage a music tour, and you have an array of integers group_sizes where each element represents a group of friends attending tonight's concert together. The artist has time to meet two sets of fans backstage before the show. You want to choose two groups such that the combined number of people is the highest possible while still strictly below a threshold room_capacity. Given the list group_sizes and integer room_capacity, use binary search to return the maximum sum of two distinct groups in group_sizes where the sum is less than room_capacity. If no such pair exists, return -1.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""
def get_group_sum(group_sizes, room_capacity):
    group_sizes.sort()
    left = 0
    right = len(group_sizes) - 1
    mx = -1
    while left <= right:
        mid = (left + right) // 2
        if group_sizes[left] + group_sizes[mid] < room_capacity and group_sizes[left] + group_sizes[mid] > mx:
            mx = group_sizes[left] + group_sizes[mid]
        


    return mx

# print(get_group_sum([1,20,10,14,3,5,4,2], 12))
# print(get_group_sum([10,20,30], 15))

"""
print(get_group_sum([1,20,10,14,3,5,4,2], 12))
print(get_group_sum([10,20,30], 15))
"""

"""
You're working as a music producer and have two tracks track1 and track2, each represented by a sorted list of pitch values. Using the divide-and-conquer approach, merge the pitch values into a single, sorted sequence and return the resulting list.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def merged_tracks(track1, track2):
    merged = []
    tr1 = 0
    tr2 = 0

    while tr1 < len(track1) and tr2 < len(track2):
        if track1[tr1] < track2[tr2]:
            merged.append(track1[tr1])
            tr1 += 1
        elif track1[tr1] > track2[tr2]:
            merged.append(track2[tr2])
            tr2 += 1
        else:
            merged.append(track2[tr2])
            merged.append(track1[tr1])
            tr2 += 1
            tr1 += 1
    while tr1 < len(track1):
        merged.append(track1[tr1])
        tr1+=1
    while tr2 < len(track2):
        merged.append(track2[tr2])
        tr2+=1
    return merged
# time and space complexity O(n)
track1 = [1, 3, 5]
track2 = [2, 4, 6]
track3 = [10, 20]
track4 = [15, 30]

# print(merged_tracks(track1, track2))
# print(merged_tracks(track3, track4))

"""
Given a list of strings playlist, use merge sort to write a recursive merge_sort_playlist() function that accepts that returns the list of songs sorted in alphabetical order.

Pseudocode has been provided for you
"""
def merge_sort_helper(left_arr, right_arr):
    # Create an empty list to store merged result list
    # Use pointers to iterate through left_arr and right_arr
        # Compare their elements, and add the smaller element to result list
        # Increment pointer of list with smaller element
    # Add any remaining elements from the left half
    # Add any remaining elements from the right half
    # Return the merged list
    merged = []
    left = 0
    right = 0
    while left < len(left_arr) and right < len(right_arr):
        if left_arr[left] <= right_arr[right]:
            merged.append(left_arr[left])
            left += 1
        else:
            merged.append(right_arr[right])
            right += 1
    while left < len(left_arr):
        merged.append(left_arr[left])
        left += 1
    while right < len(right_arr):
        merged.append(right_arr[right])
        right += 1
    return merged
def merge_sort_playlist(playlist):
    # Base Case: 
    # If the list has 1 or 0 elements, it's already sorted

    # Recursive Cases:
    # Divide the list into two halves
    # Merge sort first half
    # Merge sort second half
    # Use the recursive helper to merge the sorted halves (pass in sorted left half, and sorted right half)
    # Return the merged list 

    if len(playlist) <= 1:
        return playlist
    lefthalf = merge_sort_playlist(playlist[:len(playlist)//2])

    righthalf = merge_sort_playlist(playlist[len(playlist)//2:])

    return merge_sort_helper(lefthalf,righthalf)

print(merge_sort_playlist(["Formation", "Crazy in Love", "Halo"]))
print(merge_sort_playlist(["Single Ladies", "Love on Top", "Irreplaceable"]))