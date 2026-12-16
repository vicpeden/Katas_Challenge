def check_usernames(username_list):
    if len(username_list) == 0:
        return False
    for username in username_list:
        if len(username) not in range(5,21):
            return False
        for char in username:
            if not (char.islower() or char.isdigit()):
                return False                
    return True

def test_is_list_empty_it_returns_False():
    assert check_usernames([]) == False

def test_if_length_of_username_is_less_than_5_function_returns_False():
    assert check_usernames(['aaaa']) == False

def test_if_length_of_username_is_5_or_more_function_returns_True():
    assert check_usernames(['aaaaaaa']) == True

def test_if_length_of_username_is_more_than_20_function_returns_False():
    assert check_usernames(['aaaaaaaaaaaaaaaaaaaaaa']) == False

def test_if_any_username_contains_upper_case_letters_function_returns_False():
    assert check_usernames(['PEDRO','POLINA']) == False




