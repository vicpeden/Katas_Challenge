num_list = [1,2,3,4,5,6]
def are_ordered(num_list):
    for i in range(0,len(num_list)-1):
        if num_list[i+1] < num_list[i]:
            return False
    return True

print(are_ordered(num_list))



   
 
        
