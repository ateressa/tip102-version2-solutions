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
print(find_closest_meme_pair_optimal(memes_1, 13))
print(find_closest_meme_pair_optimal(memes_2, 10))
print(find_closest_meme_pair_optimal(memes_3, 12))
print(find_closest_meme_pair_optimal(memes_4, 13))
"""
Example Output:

('Distracted boyfriend', 'Dogecoin to the moon!')
('Surprised Pikachu', 'Expanding brain')
('Bad Luck Brian', 'First world problems')

"""