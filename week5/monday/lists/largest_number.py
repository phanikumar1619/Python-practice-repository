
def large(nums : list[int]):
    max = nums[0]
    for i in range(len(nums)):
        if nums[i] > max:
            max = nums[i]
            
    return max


nums = [10, 25, 5, 40, 15]
a = large(nums)
print("large:",a)