def mc_max(num_list):
    max = num_list[0]
    if len(num_list) == 0:
        return 0
    else:
        for n in num_list:
            if n > max:
                max = n
        return max
test = mc_max([-2, -7, -6])
print(test)

def mc_min(num_list):
    min = num_list[0]
    if len(num_list) == 0:
        return 0
    else:
        for n in num_list:
            if n < min:
                min = n
        return min
test = mc_min([-1,-9, -50])
print(test)