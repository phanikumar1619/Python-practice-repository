def groupAnagrams(nums : list[int]):
    oplist = []
    number = []
    for k in range(len(nums)):
        orglist = []
        for i in range(k , len(nums)):
            reslist = set()
            for j in range(k , i + 1):
                reslist.add(nums[j])
            orglist.append(list(reslist))
            number.append(len(reslist))
        oplist.append(orglist)

    count = 0
    for i in number:
        count += i * i

    return count


# def patten(num : int):
#     for i in range(num):
#         for j in range(i + 1):
#             print(j , end = "")
#         print()



nums = [1, 2, 1]
a = groupAnagrams(nums)
print(a)

# num = 3
# patten(num)