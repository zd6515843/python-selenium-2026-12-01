nums = [3, 2, 6, 1]
print(sorted(nums)) # [1, 2, 3, 6] sorted不会改变list本身
print(nums) # [3, 2, 6, 1]

nums2 = [3, 2, 6, 1]
nums2.sort() # list.sort()：原地排序，直接修改 原列表，返回 None
print(nums2) # nums2 变为 [1, 2, 4, 6]

nums2.reverse() #直接修改 原列表
print(nums2) # nums2 变为 [6, 3, 2, 1]

nums = [1, 2, 6, 4]
""" first way """
print(nums[::-1]) # [4, 6, 2, 1]
reversed_nums = list(reversed(nums))
print(reversed_nums) # [4, 6, 2, 1]
print(nums) #[1, 2, 6, 4] reversed 不改变原来的list