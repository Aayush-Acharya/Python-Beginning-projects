Password = input("Enter your password\n")

Another_pass = input("Going forward?? y/n\n").strip().lower()

while Another_pass == 'y':
    if len(Password) >= 8:
        print("Length is Good")
    else:
        print("Its smaller then your P man, increase it")

    if any(ch.islower() for ch in Password):
        print("It has lowercase so its good")
    else:
        print("Everything Big is also not good, sometimes smaller is better")

    if any(ch.isdigit() for ch in Password):
        print("It has a digit, which is good")
    else:
        print("Adding the digit would be better yk")

    if any(ch.isupper() for ch in Password):
        print("It has Uppercase so its good")
    else:
        print("Dont make everything small, Yk the consequences right?")

    Another_pass = input("Going forward?? y/n\n").strip().lower()