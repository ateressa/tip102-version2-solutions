"""
You need to filter out memes that are too long from your dataset. Memes that exceed a certain length are less likely to go viral.

Write the filter_meme_lengths() function, which filters out memes whose lengths exceed a given limit. The function should return a list of meme texts that are within the acceptable length.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""
from collections import Counter


def filter_meme_lengths(memes, max_length):
    right_len_memes = []
    for i in memes:
        if len(i) <= max_length:
            right_len_memes.append(i)
    return right_len_memes


memes = ["This is hilarious!", "A very long meme that goes on and on and on...", "Short and sweet", "Too long! Way too long!"]
memes_2 = ["Just right", "This one's too long though, sadly", "Perfect length", "A bit too wordy for a meme"]
memes_3 = ["Short", "Tiny meme", "Small but impactful", "Extremely lengthy meme that no one will read"]

# print(filter_meme_lengths(memes, 20))
# print(filter_meme_lengths(memes_2, 15))
# print(filter_meme_lengths(memes_3, 10))

# both space and time complexity O(n) 
"""
Example Output:

['This is hilarious!', 'Short and sweet']
['Just right', 'Perfect length']
['Short', 'Tiny meme']
"""

"""
You want to identify the top meme creators based on the number of memes they have created.

Write the count_meme_creators() function, which takes a list of meme dictionaries and returns the creators' names and the number of memes they have created.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def count_meme_creators(memes):
    meme_count_by_creator = {}

    for obj in memes:
        if obj["creator"] in meme_count_by_creator:
            meme_count_by_creator[obj["creator"]] += 1
        else:
            meme_count_by_creator[obj["creator"]] = 1
    return meme_count_by_creator
# both time and space worst case complexity O(n), best case space complexity O(1) if only single creator, general case space complexity O(k) for k distinct creators 
memes = [
    {"creator": "Alex", "text": "Meme 1"},
    {"creator": "Jordan", "text": "Meme 2"},
    {"creator": "Alex", "text": "Meme 3"},
    {"creator": "Chris", "text": "Meme 4"},
    {"creator": "Jordan", "text": "Meme 5"}
]

memes_2 = [
    {"creator": "Sam", "text": "Meme 1"},
    {"creator": "Sam", "text": "Meme 2"},
    {"creator": "Sam", "text": "Meme 3"},
    {"creator": "Taylor", "text": "Meme 4"}
]

memes_3 = [
    {"creator": "Blake", "text": "Meme 1"},
    {"creator": "Blake", "text": "Meme 2"}
]

# print(count_meme_creators(memes))
# print(count_meme_creators(memes_2))
# print(count_meme_creators(memes_3))
"""
{'Alex': 2, 'Jordan': 2, 'Chris': 1}
{'Sam': 3, 'Taylor': 1}
{'Blake': 2}
"""

"""
You're tasked with identifying trending memes. A meme is considered "trending" if it appears in the dataset multiple times.

Write the find_trending_memes() function, which takes a list of meme texts and returns a list of trending memes, where a trending meme is defined as a meme that appears more than once in the list.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def find_trending_memes(memes):
    frequency_map = Counter(memes)
    return [movie for movie, count in frequency_map.items() if count > 1]

# space worst case O(n), best case O(1) general case O(k) for k distinct movies
# time complexity O(n)

memes = ["Dogecoin to the moon!", "One does not simply walk into Mordor", "Dogecoin to the moon!", "Distracted boyfriend", "One does not simply walk into Mordor"]
memes_2 = ["Surprised Pikachu", "Expanding brain", "This is fine", "Surprised Pikachu", "Surprised Pikachu"]
memes_3 = ["Y U No?", "First world problems", "Philosoraptor", "Bad Luck Brian"]

# print(find_trending_memes(memes))
# print(find_trending_memes(memes_2))
# print(find_trending_memes(memes_3))

"""
Example Output:

['Dogecoin to the moon!', 'One does not simply walk into Mordor']
['Surprised Pikachu']
[]
"""

"""
You want to see how memes would trend if they were posted in reverse order.

Write the reverse_memes() function, which takes a list of memes (representing the order they were posted) and returns a new list with the memes in reverse order.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""
# in place solution
def reverse_memes(memes):
    right = 0
    left = len(memes)-1

    while right < left:
        temp = memes[right]
        memes[right] = memes[left]
        memes[left] = temp
        right += 1
        left -= 1
    return memes
# space complexity O(1) time complexity O(n) not log n
memes = ["Dogecoin to the moon!", "Distracted boyfriend", "One does not simply walk into Mordor"]
memes_2 = ["Surprised Pikachu", "Expanding brain", "This is fine"]
memes_3 = ["Y U No?", "First world problems", "Philosoraptor", "Bad Luck Brian"]

# print(reverse_memes(memes))
# print(reverse_memes(memes_2))
# print(reverse_memes(memes_3))

"""
Example Output:

['One does not simply walk into Mordor', 'Distracted boyfriend', 'Dogecoin to the moon!']
['This is fine', 'Expanding brain', 'Surprised Pikachu']
['Bad Luck Brian', 'Philosoraptor', 'First world problems', 'Y U No?']
"""

"""
You've been given partially completed code to identify pairs of memes that frequently appear together in posts. However, before you can complete the implementation, you need to ensure the plan is correct and then review the provided code to identify and fix any potential issues.

Your task is to:

Plan:

Write a detailed plan (pseudocode or step-by-step instructions) on how you would approach solving this problem. Consider how you would:

Iterate through each post.

Generate pairs of memes.

Count the frequency of each pair.

Identify pairs that appear more than once.

Ensure the final result is accurate and efficient.

Review:

Examine the provided code and answer the following questions:

Are there any logical errors in the code? If so, what are they, and how would you fix them?

Are there any inefficiencies in the code that could be improved? If so, how would you optimize it?

Does the code correctly handle edge cases, such as an empty list of posts or posts with only one meme?
"""

def find_trending_meme_pairs(meme_posts):
    pair_count = {}

    for post in meme_posts:
        for i in range(len(post)):
            for j in range(len(post)):
                if i != j:
                    meme1 = post[i]
                    meme2 = post[j]

                    if meme1 > meme2:
                        meme1, meme2 = meme2, meme1
                    pair = (meme1, meme2)
                    if pair in pair_count:
                        pair_count[pair] += 1
                    else:
                        pair_count[pair] = 1
    #print("Printing pair count ", pair_count)
    trending_pairs = []
    for pair in pair_count:
        if pair_count[pair] > 2:
            trending_pairs.append(pair)

    return trending_pairs
meme_posts_1 = [
    ["Dogecoin to the moon!", "Distracted boyfriend"],
    ["One does not simply walk into Mordor", "Dogecoin to the moon!"],
    ["Dogecoin to the moon!", "Distracted boyfriend", "One does not simply walk into Mordor"],
    ["Distracted boyfriend", "One does not simply walk into Mordor"]
]

meme_posts_2 = [
    ["Surprised Pikachu", "This is fine"],
    ["Expanding brain", "Surprised Pikachu"],
    ["This is fine", "Expanding brain"],
    ["Surprised Pikachu", "This is fine"]
]

meme_posts_3 = [
    ["Y U No?", "First world problems"],
    ["Philosoraptor", "Bad Luck Brian"],
    ["First world problems", "Philosoraptor"],
    ["Y U No?", "First world problems"]
]

# print(find_trending_meme_pairs(meme_posts_1))
# print(find_trending_meme_pairs(meme_posts_2))
# print(find_trending_meme_pairs(meme_posts_3))

"""
Example Output:

[('Distracted boyfriend', 'Dogecoin to the moon!'), ('Dogecoin to the moon!', 'One does not simply walk into Mordor'), ('Distracted boyfriend', 'One does not simply walk into Mordor')]
[('Surprised Pikachu', 'This is fine')]
[('First world problems', 'Y U No?')]
"""

"""
You're tasked with analyzing the order in which memes gain popularity. Memes are posted in a sequence, and their popularity grows as they are reposted.

Write the simulate_meme_reposts() function, which takes a list of memes (representing their initial posting order) and simulate their reposting by processing each meme in the queue. Each meme can be reposted multiple times, and for each repost, it should be added back to the queue. The function should return the final order in which all reposts are processed.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def simulate_meme_reposts(memes, reposts):
    def is_all_ones(rep):
        for i in rep:
            if i != 1:
                return False
        return True
    
    reposted_memes = memes.copy()
    i = 0
    while not is_all_ones(reposts):
        if reposts[i] > 1:
            reposted_memes.append(memes[i])
            reposts[i] -= 1
        i += 1
        i %= len(reposts)
        
    return reposted_memes

# time complexity O(n^2 * m) where m is the maximum repost count max(reposts)
# space complexity O(r) where r is the sum of all repost counts sum(reposts) 

memes = ["Distracted boyfriend", "Dogecoin to the moon!", "One does not simply walk into Mordor"]
reposts = [2, 1, 3]

memes_2 = ["Surprised Pikachu", "This is fine", "Expanding brain"]
reposts_2 = [1, 2, 2]

memes_3 = ["Y U No?", "Philosoraptor"]
reposts_3 = [3, 1]

# print(simulate_meme_reposts(memes, reposts))
# print(simulate_meme_reposts(memes_2, reposts_2))
# print(simulate_meme_reposts(memes_3, reposts_3))

"""
memes = ["Distracted boyfriend", "Dogecoin to the moon!", "One does not simply walk into Mordor"]
reposts = [2, 1, 3]

memes_2 = ["Surprised Pikachu", "This is fine", "Expanding brain"]
reposts_2 = [1, 2, 2]

memes_3 = ["Y U No?", "Philosoraptor"]
reposts_3 = [3, 1]

"""

"""
You're interested in identifying groups of memes that, when combined, have a total popularity score closest to a target value. Each meme has an associated popularity score, and you want to find the two memes whose combined popularity score is closest to the target value. The list of memes is already sorted by their popularity scores.

Write the find_closest_meme_pair() function, which takes a sorted list of memes (each with a name and a popularity score) and a target popularity score. The function should return the names of the two memes whose combined popularity score is closest to the target.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def find_closest_meme_pair(memes, target):
    pair = None
    closest = float('inf')

    for i in range(len(memes)):
        for j in range(len(memes)):
            if i != j:
                if abs(target - (memes[i][1] + memes[j][1])) < closest:
                    closest = abs(target - (memes[i][1] + memes[j][1]))
                    pair = (memes[i][0], memes[j][0])
    return pair

# time complexity O(n^2)
# space complexity O(1)

def find_closest_meme_pair_optimal(memes, target):
    right = 0
    left = len(memes) - 1
    pair = None
    closest = float('inf')

    while right < left:
        sumpair = memes[right][1] + memes[left][1]
        diff = abs(sumpair - target)
       

        if diff < closest:
             pair = (memes[right][0], memes[left][0])
             closest = diff

        if  sumpair <  target:           
            right += 1
        elif sumpair > target:
            left -= 1
        else:
            return pair
    return pair

# time complexity O(n)
# space complexity O(1)
memes_1 = [("Distracted boyfriend", 5), ("Dogecoin to the moon!", 7), ("One does not simply walk into Mordor", 12)]
memes_2 = [("Surprised Pikachu", 2), ("This is fine", 6), ("Expanding brain", 9), ("Y U No?", 15)]
memes_3 = [("Philosoraptor", 1), ("Bad Luck Brian", 4), ("First world problems", 8), ("Y U No?", 13)]
memes_4 = [
    ("Distracted boyfriend", 5),
    ("Dogecoin to the moon!", 7),
    ("One does not simply walk into Mordor", 12)
]
# print(find_closest_meme_pair_optimal(memes_1, 13))
# print(find_closest_meme_pair_optimal(memes_2, 10))
# print(find_closest_meme_pair_optimal(memes_3, 12))
# print(find_closest_meme_pair_optimal(memes_4, 13))
"""
Example Output:

('Distracted boyfriend', 'Dogecoin to the moon!')
('Surprised Pikachu', 'Expanding brain')
('Bad Luck Brian', 'First world problems')

"""

"""
You are managing a podcast and need to analyze the lengths of the episodes. Given a list of episodes where each episode is represented by its duration in minutes, you want to determine how many episodes fall into each of the following time ranges: less than 30 minutes, 30 to 60 minutes, and more than 60 minutes.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def track_episode_lengths(episode_lengths):
  triple = [0,0,0]
  for i in episode_lengths:
      if i < 30:
          triple[0] += 1
      elif i <= 60:
          triple[1] +=1
      else:
          triple[2] += 1
          
  return tuple(triple)

# space complexity O(1) time complexity O(n)
episode_lengths = [15, 45, 32, 67, 22, 59, 70]
episode_lengths_2 = [10, 25, 30, 45, 55, 65, 80]
episode_lengths_3 = [30, 30, 30, 30, 30]

# print(track_episode_lengths(episode_lengths))
# print(track_episode_lengths(episode_lengths_2))
# print(track_episode_lengths(episode_lengths_3))

"""
Example Output:

(2, 3, 2)
(2, 3, 2)
(0, 5, 0)
"""


"""
You are given a list of episode lengths from a podcast series. Your task is to determine which episode length occurs most frequently. If there are multiple lengths with the same highest frequency, return the smallest episode length.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def most_frequent_length(episode_lengths):
  freq = Counter(episode_lengths)
  max_sofar = 0
  max_key = None
  for key, val in freq.items():
      if val > max_sofar:
          max_sofar = val
          max_key = key 
      elif val == max_sofar:
          if max_key is not None and max_key > key:
              max_key = key
  return max_key

#space complexity O(k) where k is the number of distinct episode_length
#time complexity O(n)
# print(most_frequent_length([30, 45, 30, 60, 45, 30])) 
# print(most_frequent_length([20, 20, 30, 30, 40, 40, 40])) 
# print(most_frequent_length([50, 60, 70, 80, 90, 100]))
# print(most_frequent_length([20, 20, 30, 30, 40, 40, 40, 10,10,10])) 
"""
Example Output:

30
40
50
10
"""

"""
Given a list of episode durations from a podcast series, find the median episode length. The median is the middle value when the list is sorted. If the list has an even number of elements, return the average of the two middle values.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""
def find_median_episode_length(durations):
  if not durations:
      return
  if len(durations) < 2:
      return durations[0]
  durations.sort()
  if len(durations) % 2 == 0:
      high_mid = len(durations) // 2
      return (durations[high_mid] + durations[high_mid-1]) / 2
  else:
      return durations[len(durations) // 2]
 
# space complexity O(n) because it uses in place sort assuming the sort algorithm doesn't use auxilary space
# time complexity nlog(n)
# print(find_median_episode_length([45, 30, 60, 30, 90])) 
# print(find_median_episode_length([90, 80, 60, 70, 50]))
# print(find_median_episode_length([30, 10, 20, 40, 30, 50])) 

"""
Example Output:

45
70
30.0
"""


"""
Given a list of podcast episodes, each with a genre and length, find the unique genres where the shortest episode length is greater than or equal to a specified threshold. Return a list of these genres sorted alphabetically.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""

def unique_genres_with_min_length(episodes, threshold):
  unorderd_set =  {genre for _, genre, dur in episodes if dur >= threshold}
  return list(sorted(unorderd_set))
#time complexity O(n + k log(k))
#space complexity O(k) where k is distinct sets with duration >= threshold
# print(unique_genres_with_min_length([("Episode 1", "Tech", 30), ("Episode 2", "Health", 45), ("Episode 3", "Tech", 35), ("Episode 4", "Entertainment", 60)], 30))  
# print(unique_genres_with_min_length([("Episode A", "Science", 40), ("Episode B", "Science", 50), ("Episode C", "Art", 25), ("Episode D", "Art", 30)], 30)) 
# print(unique_genres_with_min_length([("Episode X", "Music", 20), ("Episode Y", "Music", 15), ("Episode Z", "Drama", 25)], 20)) 

"""
Example Output:

['Entertainment', 'Health', 'Tech']
['Art', 'Science']
['Drama', 'Music']
"""

"""
You are developing a podcast management system and need to keep track of the most recent podcast episodes. Given a list of episodes where each episode is represented by a unique ID, you need to implement a function that retrieves the most recent n episodes from the list in the order they were added.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""
def get_recent_episodes(episodes, n):
#   if n >= len(episodes):
#       n = len(episodes) 
# more cleaner way
  n = min(n, len(episodes))
  ans = []
  right = len(episodes) - 1
  while n > 0:
      ans.append(episodes[right])
      right-=1
      n-=1
  return ans
# time and space complexity O(n)
episodes1 = ['episode1', 'episode2', 'episode3', 'episode4']
n = 3
#print(get_recent_episodes(episodes1, n))
episodes2 = ['ep1', 'ep2', 'ep3']
n = 2
#print(get_recent_episodes(episodes2, n))
episodes3 = ['a', 'b', 'c', 'd']
n = 5
#print(get_recent_episodes(episodes3, n))

"""
Example Output:

['episode4', 'episode3', 'episode2']
['ep3', 'ep2']
['d', 'c', 'b', 'a']

"""


"""
You are designing a feature for a podcast app that allows users to reorder their list of episodes. The episodes are initially in a stack (LIFO order). Write a function to reorder the episodes based on a list of indices specifying the new order. The indices are 0-based and represent the new position of each episode in the stack.

For instance, if the stack contains episodes [A, B, C, D] and the indices are [2, 0, 3, 1], it means that the episode originally at index 0 should move to index 2, the episode at index 1 should move to index 0, and so on.

The function should return the reordered list of episodes.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.
"""

def reorder_stack(stack, indices):
  ordered = stack.copy()
  idx = 0
  for i in indices:
      ordered[i] = stack[idx]
      idx+=1
  return ordered
      
# time and space complexity O(n)
stack1 = ['Episode1', 'Episode2', 'Episode3', 'Episode4']
indices = [2, 0, 3, 1]
#print(reorder_stack(stack1, indices)) 

stack2 = ['A', 'B', 'C', 'D']
indices = [1, 2, 3, 0]
#print(reorder_stack(stack2, indices)) 

stack3 = ['Alpha', 'Beta', 'Gamma']
indices = [0, 2, 1]
#print(reorder_stack(stack3, indices)) 

"""
Example Output:

['Episode2', 'Episode4', 'Episode1', 'Episode3']
['D', 'A', 'B', 'C']
['Alpha', 'Gamma', 'Beta']

"""

"""
You are building a feature for a podcast app that helps users identify the longest period of time between listening to consecutive episodes of a podcast. Given a list of episode listen timestamps (in minutes since midnight) sorted in ascending order, your task is to determine the longest gap between consecutive listens.

Write a function to find the longest gap between consecutive listens.

Evaluate the time and space complexity of your solution. Define your variables and provide a rationale for why you believe your solution has the stated time and space complexity.

"""

def find_longest_gap(timestamps):
  longest = 0

  for i in range(1, len(timestamps)):
      longest = max(longest, timestamps[i] - timestamps[i-1])
  return longest

# time complexity O(n) space complexity O(1)
timestamps1 = [30, 50, 70, 100, 120, 150]
print(find_longest_gap(timestamps1))

timestamps2 = [10, 20, 30, 50, 60, 90]
print(find_longest_gap(timestamps2))

timestamps3 = [5, 10, 15, 25, 35, 45]
print(find_longest_gap(timestamps3))

"""
Example Output:

30
30
10
"""