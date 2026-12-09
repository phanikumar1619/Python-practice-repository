# def large(nums : list[int]):
#     # max = []
#     seen = set()
#     dics = {}
#     for i in nums:
#         count = 0
#         for j in nums:
#             if i == j and i not in seen:
#                 # count += 1
#                 if i in dics:
#                     dics[i] += 1
#                 else:
#                     dics[i] = 1
        # print('{} count is {}'.format(nums[i] , count))
    #     seen.add(i)
    #     max.append(count)
    # cleaned = [item for item in max if item]
    # dics = dict(zip(list(seen), cleaned))
#     return dics


# nums = [1, 2, 2, 3, 1, 1, 4]
# a = large(nums)
# for key, value in a.items():
#     print(f"{key}: {value}")



# def large(nums: list[int]):
#     counts = []
#     seen = set()
#     unique_nums = []

#     for i in range(len(nums)):
#         if nums[i] not in seen:
#             count = 0
#             for j in range(len(nums)):
#                 if nums[i] == nums[j]:
#                     count += 1
#             seen.add(nums[i])
#             unique_nums.append(nums[i])
#             counts.append(count)

#     dics = dict(zip(unique_nums, counts))
#     return dics


# nums = [1, 2, 2, 3, 1, 1, 4]
# a = large(nums)

# # Fixed loop using .items() and printing key, value
# for key, value in a.items():
#     print(f"{key}: {value}")




def large(nums : list[int]):
    dics = {}
    for i in nums:
        if i in dics:
            dics[i] += 1
        else:
            dics[i] = 1
    return dics


nums = [1, 2, 2, 3, 1, 1, 4]
a = large(nums)
for key, value in a.items():
    print(f"{key}: {value}")