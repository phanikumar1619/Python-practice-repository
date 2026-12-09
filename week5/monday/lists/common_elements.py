def duplicate(num1 : list[int] , num2 : list[int]):
    max = []
    for i in num1:
        for j in num2:
            if i == j:
                max.append(i)
            
    return max

nums1 = [1, 2, 3, 4, 5]
nums2 = [3, 4, 5, 6, 7]
a = duplicate(nums1 , nums2)
print(a)