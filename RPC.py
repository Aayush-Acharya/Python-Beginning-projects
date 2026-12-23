import random

_orig_input, idkman = input, {"y", "n", "1", "2", "3"}
def input(p=""):
    while (v := _orig_input(p).strip()) not in idkman: print("(insert correct input)")
    return v

B=str(input("Press Y to keep playing, N to stop\n")).lower()
if B=='y':
    while B=='y':

        SysChoice = random.randint(1, 3)
        UserChoice=int(input("Rock:1  Paper:2  sissor:3\n"))

        if UserChoice==SysChoice:
            print("Its a tie man")

        elif UserChoice==1 and SysChoice==2:
            print("You chose Rock, Sys Paper, You lost man😭")

        elif UserChoice==2 and SysChoice==3:
            print("You chose Paper, Sys chose Sissor, You lost man 😭")

        elif UserChoice==3 and SysChoice==1:
            print("You chose sissor, Sys chose rock, You lost man 😭")

        elif UserChoice==2 and SysChoice==1:
            print("You chose Paper, Sys Rock,You Wonnnn, WOW man 😭")

        elif UserChoice==3 and SysChoice==2:
            print("You chose Sissor, Sys chose Paper,You Wonnnn, WOW man 😭")

        elif UserChoice==1 and SysChoice==3:
            print("You chose Rock, Sys chose Sissor, You Wonnnn, WOW man 😭")

        B=input("Press Y to keep playing, N to stop\n")

elif B=='n':
    print("Program exitted")