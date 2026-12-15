def check_students(student_list, cohort_name):
    for item in student_list:
        if item["cohort"] != cohort_name:
            return False
    return True
print(check_students([
    {"name": "Ben", "cohort": "April"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}
  ], "April"))
            
            