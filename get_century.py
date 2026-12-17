
def get_century(year):
    year_short = year // 100 + 1
    if year_short in range(10,21):
        return f"{year_short}th"
    elif year_short % 10  == 1:
        return f"{year_short}st"
    elif year_short % 10 == 2:
        return f"{year_short}nd"
    elif year_short % 10 == 3:
        return f"{year_short}rd"
    else:
        return f"{year_short}th"
    
    

def test_if_suffix_is_st():
    assert get_century(2005)[-2:] == "st"
    assert get_century(3041)[-2:] == "st"
    
def test_if_suffis_is_nd():
    assert get_century(5150)[-2:] == "nd"
    assert get_century(4180)[-2:] == "nd"

def test_if_suffix_is_rd():
    assert get_century(2222)[-2:] == "rd"
    assert get_century(6262)[-2:] == "rd"
    
def test_if_suffix_is_th():
    assert get_century(3999)[-2:] == "th"
    assert get_century(4545)[-2:] == "th"
    
def test_if_10th_and_20th_century_return_th():
    assert get_century(1444)[-2:] == "th"
    assert get_century(1125)[-2:] == "th"
    
def test_if_year_is_3_digits():
    assert get_century(333)[-2:] == "th"
    assert get_century(123)[-2:] == "nd"
   
def test_if_any_year_return_correct_century():
    assert get_century(1996) == "20th" 
    assert get_century(2226) == "23rd"
    
def test_2_digits_year():
    assert get_century(12) == "1st"
    assert get_century(37) == "1st"
