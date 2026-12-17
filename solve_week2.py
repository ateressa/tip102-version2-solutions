from collections import Counter
import json
import string
# def space_crew(crew, position):
#     zipped = zip(crew, position)
#     return {key:pair for key,pair in list(zipped)}

# exp70_crew = ["Andreas Mogensen", "Jasmin Moghbeli", "Satoshi Furukawa", "Loral O'Hara", "Konstantin Borisov"]
# exp70_positions = ["Commander", "Flight Engineer", "Flight Engineer", " Flight Engineer", "Flight Engineer"] 

# ax3_crew = ["Michael Lopez-Alegria", "Walter Villadei", "Alper Gezeravci", "Marcus Wandt"]
# ax3_positions = ["Commander", "Mission Pilot", "Mission Specialist", "Mission Specialist"]

# print(json.dumps(space_crew(exp70_crew, exp70_positions), indent=4, default=str))
# print(json.dumps(space_crew(ax3_crew, ax3_positions), indent=4, default=str))


# def check_oxygen_levels(oxygen_levels, min_val, max_val):
#     return [key for key,val in oxygen_levels.items() if val < min_val or val > max_val]
    
# min_val = 19
# max_val = 22
# oxygen_levels = {
#     "Command Module": 21,
#     "Habitation Module": 20,
#     "Laboratory Module": 19,
#     "Airlock": 22,
#     "Storage Bay": 18
# }
# print(check_oxygen_levels(oxygen_levels, min_val, max_val))

# def get_winner(votes):
#     d = Counter(votes)
#     winner = None
#     maxvotes = 0

#     for key,val in d.items():
#         if val > maxvotes:
#             winner = key
#             maxvotes = val
#     return winner

# votes1 = ["Colbert", "Serenity", "Serenity", "Tranquility", "Colbert", "Colbert"]
# votes2 = ["Colbert", "Serenity", "Serenity", "Tranquility", "Colbert"]

# print(get_winner(votes1))
# print(get_winner(votes2))

# def check_if_complete_transmission(transmission):
#     """
#     :type transmission: str
#     :rtype: bool
#     """
#     lowecase = string.ascii_lowercase
#     symetric_difference = set(lowecase) ^ set(transmission)
#     return len(symetric_difference) == 0
# transmission1 = "thequickbrownfoxjumpsoverthelazydog"
# transmission2 = "spacetravel"

# print(check_if_complete_transmission(transmission1))
# print(check_if_complete_transmission(transmission2))

# def remove_low_rated_destinations(destinations, rating_threshold):
#   return {key:val for key, val in destinations.items() if val >= rating_threshold}

# destinations = {"Paris": 4.8, "Berlin": 3.5, "Addis Ababa": 4.9, "Moscow": 2.8}
# destinations2 = {"Bogotá": 4.8, "Kansas City": 3.9, "Tokyo": 4.5, "Sydney": 3.0}

# print(remove_low_rated_destinations(destinations, 4.0))
# print(remove_low_rated_destinations(destinations2, 4.9))


# def decode_message(key, message):
#     key = "".join(key.split(' '))
#     vals = string.ascii_lowercase
#     index = 0
#     mapping = {}
#     text = []
#     for i in key:
#         if i not in mapping:
#             mapping[i] = vals[index]
#             index+=1
#     for i in message:
#         if i == ' ':
#             text.append(i)
#         else:
#             text.append(mapping[i])
#     return "".join(text)


# key1 = "the quick brown fox jumps over the lazy dog"
# message1 = "vkbs bs t suepuv"

# print(decode_message(key1, message1))

# key2 = "eljuxhpwnyrdgtqkviszcfmabo"
# message2 = "hntu depcte lxejw lxwntu zwx piqfx"

# print(decode_message(key2, message2))

# def find_longest_harmonious_travel_sequence(ratings):
#     # Initialize a dictionary to store the frequency of each rating
#     frequency = Counter(ratings)

#     # Count the occurrences of each rating
#     # for rating in ratings:
#     #     frequency[rating] += 1 
#     print(frequency)
#     max_length = 0

#     # Find the longest harmonious sequence
#     for rating in frequency:
#         if rating + 1 in frequency:
#             max_length = max(max_length, 
#                         frequency[rating] + frequency[rating + 1])  

#     return max_length

# ratings1 = [1, 3, 2, 2, 5, 2, 3, 7]
# ratings2 = [1, 2, 3, 4]
# ratings3 = [1, 1, 1, 1]

# print(find_longest_harmonious_travel_sequence(ratings1))  # 5
# print(find_longest_harmonious_travel_sequence(ratings2))  # 2
# print(find_longest_harmonious_travel_sequence(ratings3))  # 0

# def most_popular_even_destination(destinations):
#   freq = Counter(destinations)
#   dst = float('inf')
#   count = -1
#   changed = False
#   for key, val in freq.items():
#     if key % 2 == 0:
#         if dst > key and count <= val or dst < key and count < val:
#            dst = key
#            count = val
#            changed = True
    
#   return dst if changed else -1

# destinations1 = [0, 1, 2, 2, 4, 4, 1]
# destinations2 = [4, 4, 4, 9, 2, 4]
# destinations3 = [29, 47, 21, 41, 13, 37, 25, 7]

# print(most_popular_even_destination(destinations1))
# print(most_popular_even_destination(destinations2))
# print(most_popular_even_destination(destinations3))

def find_attractions(tourist_list1, tourist_list2):
  dest = []
  dist = float('inf')

  for i in range(len(tourist_list1)):
    if tourist_list1[i] in tourist_list2:
      idx = tourist_list2.index(tourist_list1[i])
      if i + idx <= dist:
        dist = i + idx
        dest.append(tourist_list1[i])
  return dest


tourist_list1 = ["Eiffel Tower","Louvre Museum","Notre-Dame","Disneyland"]
tourist_list2 = ["Colosseum","Trevi Fountain","Pantheon","Eiffel Tower"]

print(find_attractions(tourist_list1, tourist_list2))

tourist_list1 = ["Eiffel Tower","Louvre Museum","Notre-Dame","Disneyland"]
tourist_list2 = ["Disneyland","Eiffel Tower","Notre-Dame"]

print(find_attractions(tourist_list1, tourist_list2))

tourist_list1 = ["beach","mountain","forest"]
tourist_list2 = ["mountain","beach","forest"]

print(find_attractions(tourist_list1, tourist_list2))