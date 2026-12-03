def large(nums : list[int]):
    max = []
    seen = set()
    for i in range(len(nums)):
        count = 0
        for j in range(len(nums)):
            if nums[i] == nums[j] and nums[i] not in seen:
                count += 1
            else:
                continue
        # print('{} count is {}'.format(nums[i] , count))
        seen.add(nums[i])
        max.append(count)
    return max


nums = [1, 2, 2, 3, 1, 1, 4]
a = large(nums)
print(a)