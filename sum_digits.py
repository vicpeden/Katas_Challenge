number = "is105#"
def sum_digits(number):
    numstring = str(number)
    total = 0
    for num in numstring:
        if num.isdigit():
            total += int(num)
    return total
print(sum_digits(number))
