#return the highest even number give a list

def highest_even1(number_list):
    highest_even=None
    for item in number_list:
        if (item%2==0):
            if (highest_even is None or item > highest_even):
                highest_even=item
    return highest_even


def highest_even2(number_list):
    even_numbers=[]
    for item in number_list:
        if (item%2==0):
            even_numbers.append(item)
    return max (even_numbers)


number_list=[10,2,3,4,8,11]
print('HIGHEST EVEN Function 1:' + str(highest_even1(number_list)))
print('HIGHEST EVEN Function 2:' + str(highest_even2(number_list   )))