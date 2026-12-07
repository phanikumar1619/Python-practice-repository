def secondlarge(nums : list[int]):
    max = nums[0]
    second = None
    for i in range(len(nums)):
        if nums[i] > max:
            max = nums[i]
    for i in nums:
        if i < max:
            second = i

    for i in range(len(nums)):
        if nums[i] < max and (second is None or nums[i] > second):
            second = nums[i]
            
    return second


nums = [10, 10, 20, 10]
a = secondlarge(nums)
if a == None:
    print("There is no second largest distinct element.")
else:
    print("second large:",a)