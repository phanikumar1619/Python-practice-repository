def groupAnagrams(strs: list[str]):
    emptydic = {}
    for i in strs:
        sort = "".join(sorted(i))
        if sort in emptydic:
            emptydic[sort].append(i)
        else:
            emptydic[sort] = [i]
    return list(emptydic.values())

strs = ["act","pots","tops","cat","stop","hat"]
a = groupAnagrams(strs)
print(a)





# text = "cat"
# print("".join(sorted(text)))