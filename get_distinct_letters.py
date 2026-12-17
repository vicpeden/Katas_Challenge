def get_distinct_letters(string_1="", string_2=""):
    return "".join(sorted(set(string_1) ^ set(string_2)))

def test_if_one_word_string_returns_string():
    assert get_distinct_letters("P") == "P"

def test_if_two_of_the_same_letters_only_one_is_returned():
    assert get_distinct_letters("pp") == "p"

def test_if_one_string_is_sorted():
    assert get_distinct_letters("accbba") == "abc"

def test_if_more_than_one_string_return_one_sorted_string_with_no_duplicates():
    assert get_distinct_letters("hello","world") == "dehrw"
