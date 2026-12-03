def secondlarge(nums : list[int]):
    max = nums[0]
    for i in range(len(nums)):
        if nums[i] > max:
            max = nums[i]

    second = nums[0]
    for i in range(len(nums)):
        if nums[i] < max and nums[i] > second:
            second = nums[i]
            
    return second


nums = [10, 25, 5, 40, 15]
a = secondlarge(nums)
print("large:",a)