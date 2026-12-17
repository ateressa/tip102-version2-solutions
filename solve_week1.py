# def find_villain(crowd, villain):
# 	return [idx for idx, vil in enumerate(crowd) if vil == villain]


# crowd = ['Batman', 'The Joker', 'Alfred Pennyworth', 'Robin', 'The Joker', 'Catwoman', 'The Joker']
# villain = 'The Joker'
# x  = find_villain(crowd, villain)
# print(x)

def shuffle(cards):
	i = 0
	j = len(cards) // 2
	mid = len(cards) // 2
	newlist = []
	while i < mid and j < len(cards):
		newlist.append(cards[i])
		newlist.append(cards[j])
		i+=1
		j+=1
	return newlist

   
	 

cards = ['Joker', 'Queen', 2, 3, 'Ace', 7]
print(shuffle(cards))

cards = [9, 2, 3, 'Joker', 'Joker', 3, 2, 9]
print(shuffle(cards))

cards = [10, 10, 2, 2]
print(shuffle(cards))

def are_equivalent(word1, word2):
    return "".join(word1) == "".join(word2)

word1 = ["bat", "man"]
word2 = ["b", "atman"]
print(are_equivalent(word1, word2))

word1 = ["alfred", "pennyworth"]
word2 = ["alfredpenny", "word"]
print(are_equivalent(word1, word2))

word1  = ["cat", "wom", "an"]
word2 = ["catwoman"]
print(are_equivalent(word1, word2))

def count_evens(lst):
    print(len([x for x in lst if len(x) % 2 == 0]))

lst = ["na", "nana", "nanana", "batman", "!"]
count_evens(lst)

lst = ["the", "joker", "robin"]
count_evens(lst)

lst = ["you", "either", "die", "a", "hero", "or", "you", "live", "long", "enough", "to", "see", "yourself", "become", "the", "villain"]
count_evens(lst)

def move_zeroes(lst):
    l = 0

    for r in range(1, len(lst)):
          if lst[l] != 0:
                l+=1
          else:
                if lst[r] != 0:
                    lst[l] = lst[r]
                    lst[r] = 0
                    l+=1
    print(lst)
            

lst = [0,0,1, 0, 2, 0, 0,0,3, 0]
move_zeroes(lst)

def left_right_difference(nums):
    answer = []
    for i in range(len(nums)):
         answer.append(sum(nums[:i]) - sum(nums[i+1:]))
    print(answer)

nums = [10, 4, 8, 3]
left_right_difference(nums)

nums = [1]
left_right_difference(nums)