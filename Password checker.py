
Password=input("Enter your password\n")

Another_pass=str(input("Going forward?? y/n\n").strip().lower())

while Another_pass=='y':
    if Another_pass == "n":
        break
    if len(Password)>=8:
        print("Length is Good")
    else:
        print("Its smaller then your P man, increase it")

    if Password.islower():
        has_lower = True
        print("It has lowercase so its good")
    else:
        print("Everything Big is also not good, sometimes smaller is better")

    if Password.isdigit():
        has_digit = True
        print("It has a digit, which is good")
    else: 
        print("Adding the digit would be better yk")

    if Password.isupper():
        has_upper = True
        print("It has Uppercase so its good")
    else:
        print("Dont make everything small, Yk the consequences right?")

    Another_pass=input("Going forward?? y/n\n").strip().lower()
