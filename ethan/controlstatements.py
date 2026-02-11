try:
    temperature = int(input("Enter current temperature of the room :"))
    if temperature > 25:
        print("its tooooooo hot in here ")
    else:
        print("its too co co cold here")
except:
    print("something went wrong")