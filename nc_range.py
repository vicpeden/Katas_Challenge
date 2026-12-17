def nc_range(length = 0, start_value= 0, step_value = 1):
    new_list = []
    for n in range(start_value, (length*step_value)+start_value, step_value):
        new_list.append(n)
    return new_list
    
    
    
def test_if_empty_argument_return_empty_list():
    assert nc_range() == []
    
def test_if_only_length_input_returns_list_0_to_length_minus_1():
    assert nc_range(5) == [0,1,2,3,4]
    
def test_if_input_length_and_start_value_return_list_start_value_to_length():
    assert nc_range(4,9) == [9,10,11,12]
    assert nc_range(5,8) == [8,9,10,11,12]
    
def test_if_return_is_correct_with_three_arguments():
    assert nc_range(3,2,3) == [2,5,8]
    assert nc_range(4,7,1) == [7,8,9,10]
    assert nc_range(3,11,10) == [11, 21, 31]