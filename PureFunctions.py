from functools import reduce


first_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
second_list = [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
boolean_list = [True, True, True, True, False]

def even_only(item):
    return item % 2 == 0


def multiply_by2(item):
    return item * 2

def accumulator(acc, item):
    print (acc,item)
    return acc + item


print("EVEN ONLY USING FILTER " + str(list(filter(even_only, first_list))))

print("ZIP FUNCTION " + str(list(zip(first_list, second_list))))

print("MAP FUNCTION " + str(list(map(multiply_by2, first_list))))

print('REDUCE FUNCTION ' +str(reduce(accumulator, first_list,0)))

print ('ALL '+ str(all(boolean_list))) #and function

print ('ANY ' + str(any(boolean_list))) #or function