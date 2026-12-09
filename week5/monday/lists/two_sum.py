def two_sum(nums , target):
    list1 = []
    for i in range(len(nums)):
        for j in range(1 , len(nums)):
            if nums[i] + nums[j] == target:
                list1.append(i)
                list1.append(j)

    return set(list1)

nums = [2, 7, 11, 15]
target = 18
a = two_sum(nums , target)
print(list(a))