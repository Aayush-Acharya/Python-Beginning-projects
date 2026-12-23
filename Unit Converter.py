User_input=str(input("Celsius or Ferenheit?? (Input) C/F: ")).lower()

if User_input == 'c':
    Celsius=float(input("Enter degrees Celsius: "))

    F=Celsius*1.8+32

    print(f"{Celsius} Degrees Celsius is {F:.2f} Degrees Ferenheit")

elif User_input=='f':
    Ferenheit=float(input("Enter degrees Ferenheit: "))

    C=(Ferenheit-32)/1.8

    print(f"{Ferenheit} Degrees Ferenheit is {C:.2f} Degrees Celsius")

else:
    print("Enter valid Unit")