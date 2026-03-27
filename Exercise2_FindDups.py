#check for duplicates in the list
some_list =['a','b','c','b','d','m','n','n']

duplicates_list=[]

for item in some_list:
    if some_list.count(item)> 1:
       if item not in duplicates_list:
         duplicates_list.append(item)

print (duplicates_list)