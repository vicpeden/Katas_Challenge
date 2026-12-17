grade_A = range(90,300)
grade_B = range(80,89)
grade_C = range(70,79)
grade_D = range(60,69)
grade_F = range(0,59)
def grade_report(num):
    if num in grade_A:
        return "A"
    elif num in grade_B:
        return "B"
    elif num in grade_C:
        return "C"
    elif num in grade_D:
        return "D"
    else:
        return "F"

def test_if_input_95_return_A():
    assert grade_report(95) == "A"
def test_if_input_80_return_B():
    assert grade_report(80) == "B"
def test_if_input_70_return_C():
    assert grade_report(70) == "C"
def test_if_input_60_return_D():
    assert grade_report(60) == "D"
def test_if_input_50_return_F():
    assert grade_report(50) == "F"