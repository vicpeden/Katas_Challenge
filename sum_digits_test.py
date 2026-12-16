def sum_digits(number):
    if number == "":
        return ""
    else:
        number_string = str(number)
        digit_count = 0    
        for n in number_string:
            if n.isdigit():
                digit_count += int(n)
    return digit_count

def test_if_empty_input_returns_empty_result():
    assert sum_digits("") == ""

def test_if_input_is_a_number_functions_returns_same_number():
    assert sum_digits(3) == 3

def test_if_input_is_more_than_one_number_function_returns_sum_of_numbers():
    assert sum_digits(12) == 3

def test_if_input_is_float_ignore_dot():
    assert sum_digits(1.2) == 3