def remove_duplicates(number_list):
    new_list = []
    for n in number_list:
        if n not in new_list:
            new_list.append(n)
    return new_list

def test_if_empty_list_return_new_list():
    assert remove_duplicates([]) == []

def test_if_non_duplicate_list_returns_same_list():
    assert remove_duplicates([1,2,3]) == [1,2,3]

def test_if_function_returns_not_duplicated():
    assert remove_duplicates([1,2,3,3]) == [1,2,3]