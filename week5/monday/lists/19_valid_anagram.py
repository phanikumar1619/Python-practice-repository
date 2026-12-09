text1 = "jar"
text2 = "jam"
list1 = {}
list2 = {}
for i in text1:
    if i in list1:
        list1[i] += 1
    else:
        list1[i] = 1


for i in text2:
    if i in list2:
        list2[i] += 1
    else:
        list2[i] = 1


if list1 == list2:
    print("true")
else:
    print("flase")
