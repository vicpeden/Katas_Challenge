def sum_args(*args):
    return sum(args)
test = (1,2,3)
print(sum_args(*test))


# manual sum
def sum_args(*args):
    total = 0
    for n in args:
        total += n
    return total
print(sum_args(1,2,3,6))
    
