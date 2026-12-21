import random

tries = 0
secret = random.randint(1, 100)


while True:
    Inp=int(input("Enter your number (1-100)"))
    tries+=1

    if secret>Inp:
        print("Go a little higher man")


    elif secret<Inp:
        print("not that high man")


    else:
        print(f"WOWWW, Youre a genius man, you got it at {tries} attempt")
        break

    