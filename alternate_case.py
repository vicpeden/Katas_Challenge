def alternate_case(string):
    # spaceless_string =  "".join(string.split())
    string_char_count = 0
    new_string = ""
    for index, char in enumerate(string):
        if char.isalpha() and string_char_count % 2 == 0:
            new_string+= char.upper()
            string_char_count += 1
        elif char == " ":
            new_string += char
        else:
            new_string += char.lower()
            string_char_count += 1
            
    return new_string
                    
print(alternate_case("hi Pedro and Polina"))
            
            
            
            
        
            
        
        
