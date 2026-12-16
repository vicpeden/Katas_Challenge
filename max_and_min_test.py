def nc_max(number_list):
    if number_list == []:
        return 0
    else:  
        max_count = number_list[0]
        for n in number_list:
            if n > max_count:
                max_count = n 
    return max_count

def nc_min(number_list):
    if number_list == []:
            return 0
    else:
        min_count = number_list[0]
        for n in number_list:
            if n < min_count:
                min_count = n 
    return min_count

def test_if_empty_list_return_zero():
    assert nc_max([]) == 0
    assert nc_min([]) == 0
    
def test_if_list_has_number_1_functions_return_number_1():
    assert nc_max([1]) == 1
    assert nc_min([1]) == 1
    
def test_if_list_has_one_digit_functions_return_that_digit():
    assert nc_max(["a"]) == "a"
    assert nc_min(["a"]) == "a"
    
def test_if_list_with_miltiple_digits_returns_highest_digit():
    assert nc_max([1,4,6,8]) == 8
    
def test_if_list_with_miltiple_digits_returns_lowest_digit():
    assert nc_min([10,4,6,8]) == 4
    
    
    
    
    

