def max_frequency(nums : list[int]):
    dics = {}
    for i in nums:
        if i in dics:
            dics[i] += 1
        else:
            dics[i] = 1
    return dics


nums = [1, 2, 2, 3, 1, 1, 4]
a = max_frequency(nums)
large = 0
val = 0
for key, value in a.items():
    if large < value:
        large = value
        val = key

print("Most frequent number:",val)

print("Frequency:",large)