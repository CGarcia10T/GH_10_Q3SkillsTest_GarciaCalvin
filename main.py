from pyscript import document, display

def signUp(e):
    document.getElementById("output").innerHTML = ""
    username = document.getElementById("user").value
    password = document.getElementById("pass").value

    charCount = 0

    for i in username:
        charCount += 1

    if charCount < 7:
        display("Your username must be at least 7 characters long.", target="output")
    else:
        passwordLength = 0
        has_letter = False
        has_number = False

        for i in password:
            passwordLength += 1
            if i.isalpha():
                has_letter = True
            elif i.isdigit():
                has_number = True

        if passwordLength < 10:
            display("Your password must be at least 10 characters long.", target="output")
        elif not has_letter:
            display("Your password must contain at least one letter.", target="output")
        elif not has_number:
            display("Your password must contain at least one number.", target="output")
        else:
            display("You have officially signed up.", target="output")

