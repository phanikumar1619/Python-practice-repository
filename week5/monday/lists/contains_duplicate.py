def duplicate(nums : list[int]):
    max = 0
    for i in range(len(nums)):
        for j in range(1 , len(nums)):
            if nums[i] == nums[j]:
                max = 1
            
    if max == 0:
        return False
    else:
        return True


nums = [4, 2, 7, 2]
a = duplicate(nums)
print(a)