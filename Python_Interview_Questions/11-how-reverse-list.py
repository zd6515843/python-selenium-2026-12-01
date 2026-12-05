"""
how do you reverse the elements of a list
"""

nums = [1, 2, 6, 4]

""" first way """
print(nums[::-1]) # [4, 6, 2, 1]

reversed_nums = list(reversed(nums))
print(reversed_nums) # [4, 6, 2, 1]
print(nums) #[1, 2, 6, 4] reversed放法不改变原来的list

