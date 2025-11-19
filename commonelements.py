def find_common_elements(list1, list2):
   
    common = []
    
    for item in list1:
        
        if item in list2 and item not in common:
            common.append(item)
    return common


list1 = [1, 2, 3, 4, 4, 7]
list2 = [3, 4, 5, 6, 3, 8]

result = find_common_elements(list1, list2)
print(result)
