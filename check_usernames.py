def check_usernames(username_list):
    for char in username_list:
        for letter in char:
            if len(char) not in range(5,21):
                return False
            elif not(letter=="_" or letter.islower() or letter.isdigit()):
                return False
        return True
print(check_usernames(['123456789asdfghjklop','samantha1']))