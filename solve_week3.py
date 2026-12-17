from collections import deque
import math

"""
There are n users in a queue waiting to stream their favorite movies, where the 0th user is at the front of the queue and the (n - 1)th user is at the back of the queue.

You are given a 0-indexed integer array movies of length n where the number of movies that the ith user would like to stream is movies[i].

Each user takes exactly 1 second to stream a movie. A user can only stream 1 movie at a time and has to go back to the end of the queue (which happens instantaneously) in order to stream more movies. If a user does not have any movies left to stream, they will leave the queue.

Return the time taken for the user at position k (0-indexed) to finish streaming all their movies.
"""
def time_required_to_stream(movies, k):
  timetaken = 0
  position = k
  queue = deque(movies)

  while queue[position] > 0:
    l = queue.popleft()
    if l - 1 >= 0:
      l -= 1
      timetaken += 1
    queue.append(l)
    position -= 1
    if position < 0:
      position = len(movies) - 1
  return timetaken


# print(time_required_to_stream([2, 3, 2], 2)) 
# print(time_required_to_stream([5, 1, 1, 1], 0))

"""
Example Output:

6
8
"""

"""
You are given a list watchlist representing a list of shows sorted by popularity for a particular user. The user wants to discover new shows they haven't heard of before by reversing the list to show the least popular shows first.

Using the two-pointer approach, implement a function reverse_watchlist() that reverses the order of the watchlist in-place. This means that the first show in the given list should become the last, the second show should become the second to last, and so on. Return the reversed list.

Do not use list slicing (e.g., watchlist[::-1]) to achieve this.

"""
# Two pointer solution
def reverse_watchlist(watchlist):
  left = 0
  right = len(watchlist) - 1

  while left < right:
    temp = watchlist[left]
    watchlist[left] = watchlist[right]
    watchlist[right] = temp
    right -= 1
    left += 1
  return watchlist

watchlist = ["Breaking Bad", "Stranger Things", "The Crown", "The Witcher"]
watch = ["hello", "world"]
# print(reverse_watchlist(watchlist)) 
# print(reverse_watchlist(watch))
"""
Example Output:

['The Witcher', 'The Crown', 'Stranger Things', 'Breaking Bad']
"""



"""
You are given a string schedule representing the lineup of shows on a streaming platform, where each character in the string represents a different show. A duplicate removal consists of choosing two adjacent and equal shows and removing them from the schedule.

We repeatedly make duplicate removals on schedule until no further removals can be made.

Return the final schedule after all such duplicate removals have been made. The answer is guaranteed to be unique.
"""
# next time you attempt eliminate the need to reverse at the end
def remove_duplicate_shows(schedule):
  lst = list(schedule)
  unique = []
  while lst:
    m = lst.pop()
    if not unique:
      unique.append(m)
    else:
      if unique[-1] == m:
        unique.pop()
      else:
        unique.append(m)
  return "".join(unique[::-1])
# print(remove_duplicate_shows("abbaca")) 
# print(remove_duplicate_shows("azxxzy")) 
"""
ca
ay
"""

"""
You manage a collection of view counts for different shows on a streaming platform. You are given an array view_counts of n integers, where n is even.

You repeat the following procedure n / 2 times:

Remove the show with the smallest view count, min_view_count, and the show with the largest view count, max_view_count, from view_counts.
Add (min_view_count + max_view_count) / 2 to the list of average view counts average_views.
Return the minimum element in average_views.
"""


"""
You have a watchlist consisting only of uppercase English letters representing movies. Each movie is represented by a unique letter.

You can apply some operations to this watchlist where, in one operation, you can remove any occurrence of one of the movie pairs "AB" or "CD" from the watchlist.

Return the minimum possible length of the modified watchlist that you can obtain.

Note that the watchlist concatenates after removing the movie pair and could produce new "AB" or "CD" pairs.

"""
def minimum_average_view_count(view_counts):
  average_views = []
  while view_counts:
    minimum = min(view_counts)
    maximum = max(view_counts)
    average_views.append((minimum + maximum) / 2)
    view_counts.remove(minimum)
    view_counts.remove(maximum)
  return min(average_views)

# print(minimum_average_view_count([7, 8, 3, 4, 15, 13, 4, 1])) 
# print(minimum_average_view_count([1, 9, 8, 3, 10, 5])) 
# print(minimum_average_view_count([1, 2, 3, 7, 8, 9])) 

def min_remaining_watchlist(watchlist):
  while 'AB' in watchlist or 'CD' in watchlist:
    if 'AB' in watchlist:
      index = watchlist.index('AB')
      watchlist = watchlist[:index] + watchlist[index+2:]
    else:
      index = watchlist.index('CD')
      watchlist = watchlist[:index] + watchlist[index+2:]
  return len(watchlist)

# optimal solution
def min_remaining_watchlist_optimal(watchlist):
    stack = []

    for movie in watchlist:
        if stack and (
            (stack[-1] == "A" and movie == "B") or
            (stack[-1] == "C" and movie == "D")
        ):
            stack.pop()
        else:
            stack.append(movie)

    return len(stack)

# print(min_remaining_watchlist("ABFCACDB")) 
# print(min_remaining_watchlist("ACBBD"))

"""
EXAMPLE USAGE:
2
5
"""


"""
You are given a 0-indexed array ratings of size n consisting of non-negative integers. Each integer represents the rating of a show in a streaming service.

You need to apply n - 1 operations to this array where, in the ith operation (0-indexed), you will apply the following on the ith element of ratings:

If ratings[i] == ratings[i + 1], then multiply ratings[i] by 2 and set ratings[i + 1] to 0. Otherwise, you skip this operation.
After performing all the operations, shift all the 0's to the end of the array.

For example, the array [1,0,2,0,0,1] after shifting all its 0's to the end, is [1,2,1,0,0,0].

Return the resulting array of ratings.
"""
def apply_rating_operations(ratings):
  r = 0
  for l in range(1, len(ratings)):
    if ratings[r] == ratings[l]:
      ratings[r] *= 2
      ratings[l] = 0
    r += 1

  left = 0
# Very cool swapping 
  for right in range(len(ratings)):
    if ratings[right] != 0:
      ratings[left], ratings[right] = ratings[right], ratings[left]
      left += 1
  return ratings
# print(apply_rating_operations([1, 2, 2, 1, 1, 0])) 
# print(apply_rating_operations([0, 1])) 
# print(apply_rating_operations([1,0,2,0,0,0,1]))


"""
Example Output:

[1, 4, 2, 0, 0, 0]
[1, 0]
"""



"""
You are managing a watchlist for a streaming service, represented by a string watchlist consisting of lowercase English letters, where each letter represents a different show.

You are allowed to perform operations on this watchlist. In one operation, you can replace a show in watchlist with another show (i.e., another lowercase English letter).

Your task is to make the watchlist a palindrome with the minimum number of operations possible. If there are multiple palindromes that can be made using the minimum number of operations, make the lexicographically smallest one.

A string a is lexicographically smaller than a string b (of the same length) if in the first position where a and b differ, string a has a letter that appears earlier in the alphabet than the corresponding letter in b.

Return the resulting watchlist string.

Implement the following pseudocode:
1. Convert the watchlist string to a list.
2. Initialize two pointers:
   * Left Pointer: Start at the beginning of the list (index 0).
   * Right Pointer: Start at the end of the list (last index).
3. While the left pointer is less than the right pointer:
   a. Compare the characters at the left and right pointers.
   b. If the characters are different:
      * Replace the character that is alphabetically later (greater) with the one that is earlier (smaller) to make the string lexicographically smaller.
   c. Move the left pointer one step to the right.
   d. Move the right pointer one step to the left.
4. Convert the list back to a string.
5. Return the resulting string.
"""

def make_smallest_watchlist(watchlist):
  watchlist = list(watchlist)
  left = 0
  right = len(watchlist) - 1

  while left < right:
    if watchlist[left] != watchlist[right]:
      if watchlist[left] < watchlist[right]:
        watchlist[right] = watchlist[left]
      else:
        watchlist[left] = watchlist[right]
    left += 1
    right -= 1
  return "".join(watchlist)
# print(make_smallest_watchlist("egcfe")) 
# print(make_smallest_watchlist("abcd")) 
# print(make_smallest_watchlist("seven")) 

"""
Example Output:
efcfe
abba
neven
"""


"""
You are managing the budget for a global expedition, where the cost of supplies is represented by an integer array costs, where costs[i] is the cost of the ith supply item.

There is a special discount available during the expedition. If you purchase the ith item, you will receive a discount equivalent to costs[j], where j is the minimum index such that j > i and costs[j] <= costs[i]. If no such j exists, you will not receive any discount.

Return an integer array final_costs where final_costs[i] is the final cost you will pay for the ith supply item, considering the special discount.
"""
def final_supply_costs(costs):
    stack = []
    result = costs.copy()

    for i in range(len(costs) - 1, -1, -1):

        while stack and stack[-1] > costs[i]:
            stack.pop()

        if stack:
            result[i] = costs[i] - stack[-1]

        stack.append(costs[i])

    return result


# print(final_supply_costs([8, 4, 6, 2, 3])) 
# print(final_supply_costs([1, 2, 3, 4, 5])) 
# print(final_supply_costs([10, 1, 1, 6])) 

"""
Example Output:

[4, 2, 4, 2, 3]
[1, 2, 3, 4, 5]
[9, 0, 1, 6]
"""

"""
During your global expedition, you encounter a series of landmarks, each represented by a string in the array landmarks. Your task is to find and return the first symmetrical landmark name. If there is no such name, return an empty string "".

A landmark name is considered symmetrical if it reads the same forward and backward.
"""

def first_symmetrical_landmark(landmarks):
  
  for lm in landmarks:
    l = 0
    r = len(lm) - 1
    found = True
    while l < r:
      if lm[l] != lm[r]:
        found = False
        break
      l+=1
      r-=1

    if found:
      return lm
    
  return ""

# print(first_symmetrical_landmark(["canyon","forest","rotor","mountain"])) 
# print(first_symmetrical_landmark(["plateau","valley","cliff"])) 

"""
Example Output:

rotor

"""


"""
During your global expedition, you are mapping out the terrain elevations, where the elevation of each point is represented by an integer. You are given a string terrain of length n, where:

terrain[i] == 'I' indicates that the elevation at the ith point is lower than the elevation at the i+1th point (elevation[i] < elevation[i + 1]).
terrain[i] == 'D' indicates that the elevation at the ith point is higher than the elevation at the i+1th point (elevation[i] > elevation[i + 1]).
Your task is to reconstruct the elevation sequence and return it as a list of integers. If there are multiple valid sequences, return any of them.

Hint: Try using two variables: one to track the smallest available number and one for the largest. As you process each character in the string, assign the smallest number when the next elevation should increase ('I'), and assign the largest number when the next elevation should decrease ('D').


"""
def terrain_elevation_match(terrain):
  seq = []
  max_elevation = len(terrain)
  min_elevation = 0
  for char in terrain:
    if char == "I":
      seq.append(min_elevation)
      min_elevation += 1
    else:
      seq.append(max_elevation)
      max_elevation -= 1
  seq.append(max_elevation)
  return seq

"""
Example Output:

[0, 4, 1, 3, 2]
[0, 1, 2, 3]
[3, 2, 0, 1]
"""
# print(terrain_elevation_match("IDID")) 
# print(terrain_elevation_match("III")) 
# print(terrain_elevation_match("DDI")) 


"""
You are recording journal entries during a global expedition, where each entry is represented by a 0-indexed integer array, logs. The concatenation of two journal entries means combining their numerals into one.

For example, concatenating the numbers 15 and 49 results in 1549.

Your task is to calculate the total concatenation value of all the journal entries, which starts at 0. To do this, perform the following steps until no entries remain:

If there are at least two entries in the logs, concatenate the first and last entries, add the result to the current concatenation value, and then remove these two entries.
If there is only one entry left, add its value to the concatenation value and remove it from the array.
Repeat until the array logs is empty
Return the final concatenation value after all entries have been processed.
"""


def find_the_log_conc_val(logs):
    val = 0
    left = 0
    right = len(logs) - 1

    while left < right:
        first = logs[left]
        last = logs[right]
        temp = last

        first *= 10

        while temp >= 10:
            first *= 10
            temp //= 10

        val += first + last

        left += 1
        right -= 1

    if left == right:
        val += logs[left]

    return val

# print(find_the_log_conc_val([7, 52, 2, 4])) 
# print(find_the_log_conc_val([5, 14, 13, 8, 12])) 
# print(find_the_log_conc_val([5])) 
"""
Example Output:

596
673
"""


"""
During a global expedition, explorers must gather supplies from a limited stockpile, which includes two types of resources: type 0 (e.g., food rations) and type 1 (e.g., medical kits). The explorers are lined up in a queue, each with a specific preference for one of the two types of resources.

The number of supplies in the stockpile is equal to the number of explorers. The supplies are stacked in a pile. At each step:

If the explorer at the front of the queue prefers the resource on the top of the stack, they will take it and leave the queue.
Otherwise, they will leave the resource and go to the end of the queue.
This process continues until no explorer in the queue wants to take the top resource, leaving some explorers unable to gather the supplies they need.

You are given two integer arrays explorers and supplies, where supplies[i] is the type of the ith resource in the stack (i = 0 is the top of the stack) and explorers[j] is the preference of the jth explorer in the initial queue (j = 0 is the front of the queue). Return the number of explorers that are unable to gather their preferred supplies.
"""

def count_explorers(explorers, supplies):
  queue = deque(explorers)
  stack = deque(supplies)
  i = 0
  maximum_loop = len(explorers) * len(supplies)

  while i < maximum_loop:
    exp = queue.popleft()

    if exp == stack[0]:
      stack.popleft()
    else:
      queue.append(exp)
    i += 1
    if not stack:
      break
  return len(queue)



def count_explorers_optimal(explorers, supplies):
    queue = deque(explorers)
    stack = deque(supplies)
    attempts = 0

    while queue and attempts < len(queue):
        exp = queue.popleft()

        if exp == stack[0]:
            stack.popleft()
            attempts = 0
        else:
            queue.append(exp)
            attempts += 1

    return len(queue)
"""
Example Output:

0
3
"""
# print(count_explorers([1, 1, 0, 0], [0, 1, 0, 1]))  
# print(count_explorers([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1])) 


"""
During your global expedition, you are analyzing a binary terrain string, terrain, where 0 represents a valley and 1 represents a hill. You need to count the number of non-empty balanced subsections in the terrain. A balanced subsection is defined as a contiguous segment of the terrain where an equal number of valleys (0s) and hills (1s) appear, and all the 0s and 1s are grouped consecutively.

Your task is to return the total number of these balanced subsections. Note that subsections that occur multiple times should be counted each time they appear.
"""
def count_balanced_terrain_subsections(terrain):
    if len(terrain) <= 1:
       return 0
    prev = 0
    group_count = []
    count = 1
    for i in range(1, len(terrain)):
       
       if terrain[prev] == terrain[i]:
          count += 1
       else:
          group_count.append(count)
          count = 1
          prev = i
    if sum(group_count) < len(terrain):
       group_count.append(count)

    ans = 0
    for i in range(1, len(group_count)):
       print(group_count[i-1], group_count[i])
       ans += min(group_count[i-1], group_count[i])

    return ans

print(count_balanced_terrain_subsections("00110011")) 
print(count_balanced_terrain_subsections("10101"))
print(count_balanced_terrain_subsections("000110000111"))
print(count_balanced_terrain_subsections("010"))
"""
Example Output:

6
4

"""



"""
During your global expedition, you are monitoring various transmissions, each consisting of some signals separated by a single space. You are given a searchSignal and need to check if it occurs as a prefix to any signal in a transmission.

Return the index of the signal in the transmission (1-indexed) where searchSignal is a prefix of this signal. If searchSignal is a prefix of more than one signal, return the index of the first signal (minimum index). If there is no such signal, return -1.

A prefix of a string s is any leading contiguous substring of s.
"""

def is_prefix_of_signal(transmission, searchSignal):
  def is_prefix(trans, sig):
    if len(sig) > len(trans):
      return False
    right = 0
    while right < len(sig):
       if trans[right] != sig[right]:
          return False
       right += 1 
    return True
  enm = enumerate(transmission.split(' '), 1)
  for key, val in enm:
     if is_prefix(val, searchSignal):
        return key
  return -1

# print(is_prefix_of_signal("i love eating burger", "burg")) 
# print(is_prefix_of_signal("this problem is an easy problem", "pro")) 
# print(is_prefix_of_signal("i am tired", "you")) 

"""
Example Output:

4
2
-1
"""