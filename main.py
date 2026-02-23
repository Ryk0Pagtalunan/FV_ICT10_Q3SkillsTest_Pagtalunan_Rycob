from pyscript import display, document

def make_acc(e):
    document.getElementById('output').innerHTML = ""

    username = document.getElementById("username").value    #To get the username entered and length
    user_len = len(username)

    password = document.getElementById("password").value    #To get the password entered and length
    pass_len = len(password)

    letter_check = False    #Code that always loops to check if the password entered has a digit and a letter
    number_check = False
    for req in password:
        if req.isalpha():
            letter_check = True
        if req.isdigit():
            number_check = True

    #Code to check everything, give unique dialogue in each different situation, and tells what's wrong/missing
    if not user_len < 7:
        if not pass_len < 10:
            if letter_check == True:
                if number_check == True:
                    display("Account Successfully Created!", target="output", append=False)
                else:
                    display(f"""The Password needs to contain at least one number\nAccount Creation Denied""", target="output", append=False)
            elif letter_check == False and number_check == False:
                display(f"""The Password needs to contain at least one letter and one number\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The Password needs to contain at least one letter\nAccount Creation Denied""", target="output", append=False)
        else:
            if letter_check == False or number_check == False:
                display(f"""The Password needs to contain at least 10 digits\none letter, and one number\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The Password needs to contain at least 10 digits\nAccount Creation Denied""", target="output", append=False)


    elif not pass_len < 10:
        if letter_check == True:
            if number_check == True:
                display(f"""The username must contain at least 7 digits\nPassword is all good though\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The username must contain at least 7 digits\nPassword should also contain at least one number\nAccount Creation Denied""", target="output", append=False)
        elif letter_check == False and number_check == False:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least one number and letter\nAccount Creation Denied""", target="output", append=False)
        else:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least on letter\nAccount Creation Denied""", target="output", append=False)
    else:
        if letter_check == False or number_check == False:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least 10 digits, one letter, and one number\nAccount Creation Denied""", target="output", append=False)
        else:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least 10 digits\nAccount Creation Denied""", target="output", append=False)